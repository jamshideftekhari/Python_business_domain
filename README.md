# Calculator App

A Flask web application that provides two calculators:

- **Arithmetic Calculator** — Add, subtract, multiply, and divide two numbers
- **Discount & Tax Calculator** — Calculate the final price after applying a discount and tax

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   python app.py
   ```

4. Open http://127.0.0.1:5000/ in your browser.

## Project Structure

```
├── app.py                          # Flask application
├── Calculator.py                   # Arithmetic functions (add, subtract, multiply, divide)
├── Discount_tax_calculator.py      # Discount and tax calculation
├── requirements.txt                # Python dependencies
├── README.md
└── templates/
    ├── base.html                   # Shared layout with navbar
    ├── index.html                  # Landing page
    ├── calculator.html             # Arithmetic calculator form
    └── discount_tax.html           # Discount & tax calculator form
```

## Features

- Clean Bootstrap 5 UI with responsive layout
- Input validation with flash error messages
- Division by zero handling
- Form values persist after submission
