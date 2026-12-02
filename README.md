# Poteto 🥔

**너는 감자다.** Poteto는 Swift 프로젝트에서 요구사항을 질문으로 다듬고, 합의한 동작을 테스트로 확인하는 스킬 묶음입니다. 설계를 정할 때는 `poteto-grill`을, 구현을 시작할 때는 `poteto-tdd`를 쓰세요.

## 설치

작업할 프로젝트 폴더에서 실행하면 Codex에 Poteto 스킬 6개가 설치됩니다.

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/poteto \
  --agent codex --skill '*' --yes
```

두 스킬만 쓰려면 `--skill '*'`를 `--skill poteto-grill poteto-tdd`로 바꾸세요. 설치 후 해당 프로젝트에서 새 Codex 세션을 엽니다.

## 이렇게 사용하세요

### 1. `poteto-grill`로 동작 정하기

```text
$poteto-grill 프로필 편집 화면에서 저장을 연달아 눌렀을 때 어떻게 처리할지 정하자.
기존 저장 흐름부터 살펴보고, 내가 결정할 것만 물어봐. 아직 코드는 수정하지 마.
```

감자는 현재 코드에서 저장 요청이 언제 시작되고 끝나는지 확인합니다. 기존 동작만으로 결정할 수 없는 부분을 묻고, 답을 관찰 가능한 완료 조건으로 정리합니다. 예를 들어 “저장 중 다시 눌러도 요청은 한 번만 전송된다”, “실패하면 입력을 유지하고 다시 저장할 수 있다”처럼 정합니다.

### 2. `poteto-tdd`로 합의한 동작 구현하기

같은 대화에서 방금 정한 조건을 넘겨주세요. 요구사항이 이미 분명하면 이 단계부터 시작해도 됩니다.

```text
$poteto-tdd 방금 합의한 두 조건을 구현해줘. 저장 요청이 끝나기 전에 두 번 눌러서
지금 어떤 테스트가 실패하는지 먼저 보고, 고친 뒤 같은 테스트를 다시 실행해줘.
```

결과에서 어떤 입력으로 실패를 재현했는지, 수정 후 어떤 테스트가 통과했는지 볼 수 있습니다. 실패를 재현하지 못했거나 테스트를 실행할 수 없었다면 그 이유를 남깁니다.

설계부터 구현·리뷰·검증까지 한 번에 맡길 때는 `$poteto-work 프로필 중복 저장을 고치고 요구사항별 결과를 알려줘`처럼 요청하세요. Claude 플러그인에서는 `/poteto:poteto-grill`, `/poteto:poteto-tdd`로 호출합니다.

[Poteto 스킬별 사용법과 삭제 방법](plugins/poteto/README.md) · [Claude 설치·전체 Swift 스킬 목록·개발 안내](docs/distribution.md) · [MIT 라이선스](LICENSE)
