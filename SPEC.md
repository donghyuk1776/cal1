# SPEC: 계산기 모듈 (Calculator Module)

## 1. 모듈 구조
```
calc1/
├── calculator/
│   ├── __init__.py
│   └── calculator.py
└── tests/
    └── test_calculator.py
```

- 패키지명: `calculator`
- 핵심 구현 파일: `calculator/calculator.py`
- `calculator/__init__.py`에서 주요 함수를 re-export 하여 `from calculator import add` 형태로 사용 가능하게 한다.

## 2. 공개 인터페이스 (Public API)

### 2.1 예외 클래스
```python
class CalculatorError(Exception):
    """계산기 모듈의 기본 예외."""

class InvalidOperandError(CalculatorError, TypeError):
    """숫자가 아닌 피연산자가 입력된 경우 발생."""

class DivisionByZeroError(CalculatorError, ZeroDivisionError):
    """0으로 나누기를 시도한 경우 발생."""
```

### 2.2 함수 시그니처

| 함수 | 시그니처 | 설명 |
|------|----------|------|
| `add` | `add(a: int \| float, b: int \| float) -> int \| float` | a + b 반환 |
| `subtract` | `subtract(a: int \| float, b: int \| float) -> int \| float` | a - b 반환 |
| `multiply` | `multiply(a: int \| float, b: int \| float) -> int \| float` | a * b 반환 |
| `divide` | `divide(a: int \| float, b: int \| float) -> float` | a / b 반환 |

모든 함수는 내부적으로 공통 검증 함수 `_validate_numbers(a, b)`를 호출하여
피연산자가 `int` 또는 `float`인지 확인한다 (`bool`은 제외).

### 2.3 예외 규칙
- `a` 또는 `b`가 `int`/`float`가 아니면(`bool` 포함) `InvalidOperandError`를 발생시킨다.
- `divide(a, b)`에서 `b == 0`이면 `DivisionByZeroError`를 발생시킨다.

## 3. 동작 명세 (Behavior)

| 함수 | 입력 | 출력/동작 |
|------|------|-----------|
| `add(2, 3)` | int, int | `5` |
| `add(2.5, 1)` | float, int | `3.5` |
| `subtract(5, 3)` | int, int | `2` |
| `multiply(4, 2.5)` | int, float | `10.0` |
| `divide(6, 3)` | int, int | `2.0` |
| `divide(1, 0)` | int, int(0) | `DivisionByZeroError` 발생 |
| `add("1", 2)` | str, int | `InvalidOperandError` 발생 |
| `add(True, 1)` | bool, int | `InvalidOperandError` 발생 |

## 4. 에러 처리 정책
- 모든 공개 함수는 입력 검증을 함수 최초 진입 시점에 수행한다.
- 발생하는 예외는 표준 `TypeError`/`ZeroDivisionError`를 상속하므로,
  기존 코드에서 표준 예외로도 캐치 가능하다.

## 5. 테스트 명세
`tests/test_calculator.py`에서 다음을 검증한다.
- 각 함수의 정상 케이스(정수, 실수, 음수, 0 포함)
- `divide`의 0으로 나누기 예외
- 숫자가 아닌 타입(str, None, bool, list) 입력 시 예외
- 경계값 (예: `add(0, 0)`, `multiply(0, 100)`)

## 6. 사용 예시
```python
from calculator import add, subtract, multiply, divide

add(2, 3)          # 5
subtract(5, 2)      # 3
multiply(3, 4)       # 12
divide(10, 2)        # 5.0
```
