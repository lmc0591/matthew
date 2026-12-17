# 3D 모델 (CC0)

`matthew` 저장소에서 게임이 직접 불러오는 GLB 모델입니다. 모두 **CC0 1.0 (퍼블릭 도메인)** 이라
출처 표기 없이 상업적 사용까지 자유롭게 쓸 수 있습니다. (표기는 남겨 둡니다.)

| 파일 | 게임에서 쓰는 곳 | 크기 |
| --- | --- | --- |
| `knight.glb` | 갑옷 병사 (`skeleton`) | 344 KB |
| `water.glb` | 물방울 정령 (`slime`) | 209 KB |
| `fire.glb` | 화염 정령 (`imp`) | 271 KB |
| `golem.glb` | 가시 골렘 (`golem`) | 358 KB |
| `sorceress.glb` | 그림자 마법사 (`mage`) | 243 KB |
| `banshee.glb` | 동굴 망령 (`bat`) | 268 KB |
| `dragon.glb` | 보스 | 261 KB |

- 출처: **placebound-figures** — https://github.com/dariuszparys/placebound-figures (CC0 1.0, `LICENSE-placebound-figures.txt`)
- 15,000~18,000 삼각형, 텍스처 없이 역할별 재질(`body`·`cloth`·`skin`·`trim`·`metal`·`eye`)과
  베이크된 버텍스 컬러로 구성되어 있어 게임 안에서 몬스터 색으로 다시 칠해 씁니다.
- `EXT_meshopt_compression` 으로 압축되어 있어 three.js `GLTFLoader` 에 `MeshoptDecoder` 를 붙여 읽습니다.
- 모델 로딩이 늦거나 실패하면 게임은 절차적으로 만든 3D 메쉬로 그대로 플레이됩니다.
