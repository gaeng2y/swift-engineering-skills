# Poteto · 너는 감자다

**Version:** 0.2.0

감자는 코드에서 확인할 수 있는 사실은 직접 캐고, 사용자만 정할 결정을 묻습니다. 요구사항에 번호를 붙이고 끝에서 같은 번호로 실제로 본 결과를 돌려줍니다. 기능 하나를 처음부터 맡기려면 `poteto-work`, 필요한 단계만 쓰려면 아래에서 고르세요.

| 스킬 | 언제 쓰나요? |
|---|---|
| [poteto-work](skills/poteto-work/SKILL.md) | 기능·버그·리팩터를 합의부터 검증까지 맡길 때 |
| [poteto-grill](skills/poteto-grill/SKILL.md) | 구현 전에 설계 결정을 질문으로 좁힐 때 |
| [poteto-tdd](skills/poteto-tdd/SKILL.md) | 실패 사례부터 고치거나 기존 동작을 고정할 때 |
| [poteto-prove](skills/poteto-prove/SKILL.md) | 요구사항별 증거와 남은 확인을 보고할 때 |
| [poteto-verify](skills/poteto-verify/SKILL.md) | iOS 시뮬레이터에서 화면을 조작하거나 기능 맵을 점검할 때 |
| [poteto-review](skills/poteto-review/SKILL.md) | 합의한 요구사항과 프로젝트 규칙으로 diff를 리뷰할 때 |

```text
$poteto-grill 편집 도중 뒤로 가면 입력을 어떻게 처리할지 기존 화면부터 보고 같이 정하자.
$poteto-tdd 방금 정한 입력 보존 조건을 실패 테스트로 재현하고, 고친 뒤 같은 테스트로 확인해줘.
$poteto-work 저장을 연달아 눌러도 한 번만 반영되게 고쳐줘.
$poteto-verify 목록과 검색에서 각각 상세를 열고 뒤로 가면 어디로 돌아오는지 확인해줘.
```

Codex에서는 위처럼 호출합니다. Claude 플러그인에서는 `/poteto:poteto-grill`처럼 묶음 이름을 붙입니다. 전체 작업과 시뮬레이터 검증은 직접 호출하거나 사용자가 해당 작업을 요청했을 때 진행합니다. 앱 실행 범위는 대상 프로젝트의 검증 정책을 따릅니다.

## 설치와 삭제

0.1.0에서 `poteto-girll`을 설치했다면 0.2.0부터 `poteto-grill`로 호출하세요. `npx skills`로 설치한 경우 원래 설치 위치에서 `npx --yes skills@1.5.26 remove poteto-girll --yes`로 이전 이름을 정리한 뒤 [새 설치 명령](../../README.md#설치)을 실행합니다. 전역 설치였다면 두 명령에 모두 `--global`을 붙이세요.

사용할 프로젝트 디렉터리에서 로컬 체크아웃을 지정하면 여섯 스킬을 함께 설치할 수 있습니다.

```bash
npx --yes skills@1.5.26 add /path/to/swift-engineering-skills/plugins/poteto --agent codex --skill '*' --yes
```

한 개만 설치하려면 `--skill '*'` 자리에 `--skill poteto-grill`을 씁니다. 원래 설치한 디렉터리에서 아래 명령을 실행하면 이 여섯 이름만 삭제합니다. 전역 설치였다면 설치와 삭제에 모두 `--global`을 붙이세요.

```bash
npx --yes skills@1.5.26 remove poteto-work poteto-grill poteto-tdd poteto-prove poteto-verify poteto-review --yes
```

플러그인으로 쓰려면 [마켓플레이스 등록 안내](../../docs/distribution.md#install-as-a-plugin)를 따른 뒤 Codex에서 `codex plugin add poteto@swift-engineering-skills`, Claude에서 `/plugin install poteto@claude-swift-engineering`을 실행합니다. 삭제는 각각 `codex plugin remove poteto@swift-engineering-skills`, `/plugin uninstall poteto@claude-swift-engineering`입니다.
