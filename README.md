# Faulty Calculator - Testing Repository

A Python calculator application with **intentional bugs** built using Gradio for the frontend. Perfect for testing, debugging practice, or QA training.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python calculator.py
```

The application will launch a web interface at `http://localhost:7860`

## Features

- Basic arithmetic operations (Add, Subtract, Multiply, Divide)
- Advanced operations (Power, Square Root, Percentage)
- Memory storage and recall
- Calculation history

## Intentional Bugs

This calculator contains the following intentional bugs for testing purposes:

1. **Addition Bug**: Adds an extra 1 to all addition results (off-by-one error)
   - Example: 5 + 3 = 9 (instead of 8)

2. **Subtraction Bug**: Operands are reversed
   - Example: 10 - 3 = -7 (calculates 3 - 10 instead)

3. **Multiplication Bug**: Returns 1 when either operand is 0
   - Example: 5 × 0 = 1 (instead of 0)

4. **Division Bug**: Uses integer division instead of float division, no zero division error handling
   - Example: 7 ÷ 2 = 3 (instead of 3.5)
   - Example: 5 ÷ 0 = crashes with unhandled exception

5. **Power Bug**: Returns 0 for any number raised to power 0
   - Example: 5^0 = 0 (instead of 1)

6. **Square Root Bug**: No validation for negative numbers
   - Example: √(-4) = complex number or NaN

7. **Percentage Bug**: Uses wrong divisor (10 instead of 100)
   - Example: 10% of 50 = 50 (instead of 5)

8. **Error Handling Bug**: Generic exception catching without proper error messages

## Testing

This repository is designed for:
- Manual testing practice
- Automated test development
- Bug reporting exercises
- QA training scenarios

## License

MIT License - Free to use for educational and testing purposes.
