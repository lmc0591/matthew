/**
 * Vercel Serverless Function — Gemini 프록시
 *
 * 브라우저는 이 함수만 호출하고, Gemini API 키는 Vercel 환경변수에만 둔다.
 *   GEMINI_API_KEY = Google AI Studio에서 받은 무료 키
 *
 * 응답 형식(항상 200, 본문의 ok 로 성공/실패를 알린다 → 브라우저 콘솔에 오류를 남기지 않음)
 *   { ok: true,  text: "..." }        성공
 *   { ok: false, error: "..." }       실패(키 없음·한도 초과 등) → 게임은 기본 대사로 넘어감
 */

const DEFAULT_MODEL = 'gemini-2.5-flash';
const MAX_PROMPT = 4000;

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ ok: false, error: 'method-not-allowed' });
  }

  // 같은 사이트에서 온 요청만 허용 (공개 주소를 다른 곳에서 가져다 쓰는 것을 막는다)
  const host = req.headers.host;
  const origin = req.headers.origin;
  if (origin) {
    let ok = false;
    try { ok = new URL(origin).host === host; } catch (e) { ok = false; }
    if (!ok) return res.status(403).json({ ok: false, error: 'origin-not-allowed' });
  }

  const key = process.env.GEMINI_API_KEY;
  if (!key) return res.status(200).json({ ok: false, mode: 'no-key', error: 'GEMINI_API_KEY-not-set' });

  let data = req.body;
  if (typeof data === 'string') {
    try { data = JSON.parse(data); } catch (e) { data = {}; }
  }
  if (!data || typeof data !== 'object') data = {};

  const prompt = String(data.prompt || '').slice(0, MAX_PROMPT);
  const system = String(data.system || '').slice(0, MAX_PROMPT);
  const model = /^gemini-[a-z0-9.\-]+$/i.test(String(data.model || '')) ? data.model : DEFAULT_MODEL;
  if (!prompt) return res.status(400).json({ ok: false, error: 'no-prompt' });

  const body = {
    contents: [{ role: 'user', parts: [{ text: prompt }] }],
    generationConfig: {
      temperature: 0.95,
      topP: 0.95,
      maxOutputTokens: 520,
      thinkingConfig: { thinkingBudget: 0 }
    }
  };
  if (system) body.systemInstruction = { parts: [{ text: system }] };

  try {
    const r = await fetch(
      `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(key)}`,
      { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }
    );
    const j = await r.json().catch(() => null);
    if (!r.ok) {
      const why = (j && j.error && (j.error.status || j.error.message)) || ('http-' + r.status);
      return res.status(200).json({ ok: false, error: String(why).slice(0, 120) });
    }
    const cand = j && j.candidates && j.candidates[0];
    const parts = (cand && cand.content && cand.content.parts) || [];
    const text = parts.map((p) => (p && p.text) || '').join('').trim();
    if (!text) return res.status(200).json({ ok: false, error: 'empty-answer' });
    return res.status(200).json({ ok: true, text, model });
  } catch (e) {
    return res.status(200).json({ ok: false, error: 'upstream-failed' });
  }
}
