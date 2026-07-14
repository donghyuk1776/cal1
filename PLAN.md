# PLAN: 계산기 모듈 구현 계획

## 1. 목표
PRD.md, SPEC.md에 정의된 사칙연산 계산기 모듈을 구현하고 테스트로 검증한다.

## 2. 작업 순서

### Step 1. 프로젝트 구조 생성
- `calculator/` 패키지 디렉터리 생성
- `calculator/__init__.py`, `calculator/calculator.py` 생성
- `tests/` 디렉터리 및 `tests/test_calculator.py` 생성

### Step 2. 예외 클래스 구현 (`calculator/calculator.py`)
- `CalculatorError(Exception)`
- `InvalidOperandError(CalculatorError, TypeError)`
- `DivisionByZeroError(CalculatorError, ZeroDivisionError)`

### Step 3. 입력 검증 유틸 구현
- `_validate_numbers(a, b)`: `int`/`float` 여부 확인, `bool`은 거부
- 실패 시 `InvalidOperandError` 발생

### Step 4. 사칙연산 함수 구현
- `add(a, b)`
- `subtract(a, b)`
- `multiply(a, b)`
- `divide(a, b)` — 0으로 나누기 시 `DivisionByZeroError`

### Step 5. 패키지 공개 인터페이스 정리
- `calculator/__init__.py`에서 함수/예외 re-export
  (`from .calculator import add, subtract, multiply, divide, CalculatorError, InvalidOperandError, DivisionByZeroError`)

### Step 6. 단위 테스트 작성 (`tests/test_calculator.py`)
- 정상 케이스: 정수/실수/음수/0 조합
- 예외 케이스: 0으로 나누기, 잘못된 타입(str, None, bool, list)
- `pytest` 기반으로 작성

### Step 7. 테스트 실행 및 검증
- `pytest` 실행하여 전체 테스트 통과 확인
- 실패 시 원인 분석 후 구현 수정

### Step 8. 문서 최종 점검
- README 또는 SPEC.md의 사용 예시가 실제 구현과 일치하는지 확인

## 3. 산출물
- `calculator/__init__.py`
- `calculator/calculator.py`
- `tests/test_calculator.py`

## 4. 완료 조건 (Definition of Done)
- [ ] 4가지 사칙연산 함수 구현 완료
- [ ] 예외 처리(0으로 나누기, 잘못된 타입) 구현 완료
- [ ] 전체 단위 테스트 통과
- [ ] SPEC.md 사용 예시대로 정상 동작 확인

## 5. 리스크 및 참고사항
- `bool`은 파이썬에서 `int`의 서브타입이므로, 별도 검증 없이는 `True`/`False`가 숫자로 취급되어 통과할 수 있음 → `_validate_numbers`에서 명시적으로 `bool`을 거부 처리.
- 이번 범위는 사칙연산으로 한정하며, 나머지/거듭제곱 등은 PRD의 향후 고려사항으로 남겨둠.
