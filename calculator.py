import gradio as gr

class FaultyCalculator:
    """A calculator with intentional bugs for testing purposes"""

    def __init__(self):
        self.memory = 0
        self.history = []

    def add(self, a, b):
        """Addition with off-by-one error"""
        result = a + b + 1  # BUG: Adding extra 1
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        """Subtraction with reversed operands"""
        result = b - a  # BUG: Operands reversed
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        """Multiplication that fails for zero"""
        if a == 0 or b == 0:
            result = 1  # BUG: Returns 1 instead of 0
        else:
            result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result

    def divide(self, a, b):
        """Division with no error handling and integer division"""
        result = a // b  # BUG: Integer division instead of float, no zero check
        self.history.append(f"{a} ÷ {b} = {result}")
        return result

    def power(self, a, b):
        """Power function with wrong base case"""
        if b == 0:
            return 0  # BUG: Should return 1, not 0
        result = a ** b
        self.history.append(f"{a} ^ {b} = {result}")
        return result

    def square_root(self, a):
        """Square root without negative number handling"""
        result = a ** 0.5  # BUG: No check for negative numbers
        self.history.append(f"√{a} = {result}")
        return result

    def percentage(self, a, b):
        """Calculate percentage with wrong formula"""
        result = (a * b) / 10  # BUG: Should be /100, not /10
        self.history.append(f"{a}% of {b} = {result}")
        return result

    def memory_store(self, value):
        """Store value in memory"""
        self.memory = value
        return f"Stored {value} in memory"

    def memory_recall(self):
        """Recall memory value"""
        return self.memory

    def clear_history(self):
        """Clear calculation history"""
        self.history = []
        return "History cleared"

    def get_history(self):
        """Get calculation history"""
        if not self.history:
            return "No history available"
        return "\n".join(self.history[-10:])  # Last 10 operations

# Initialize calculator
calc = FaultyCalculator()

def perform_calculation(operation, num1, num2=None):
    """Perform calculation based on operation type"""
    try:
        if operation == "Add":
            return calc.add(num1, num2)
        elif operation == "Subtract":
            return calc.subtract(num1, num2)
        elif operation == "Multiply":
            return calc.multiply(num1, num2)
        elif operation == "Divide":
            return calc.divide(num1, num2)
        elif operation == "Power":
            return calc.power(num1, num2)
        elif operation == "Square Root":
            return calc.square_root(num1)
        elif operation == "Percentage":
            return calc.percentage(num1, num2)
        else:
            return "Invalid operation"
    except Exception as e:
        return f"Error: {str(e)}"  # BUG: Catches all errors without proper handling

def update_visibility(operation):
    """Update input visibility based on operation"""
    if operation == "Square Root":
        return gr.update(visible=False)
    else:
        return gr.update(visible=True)

# Create Gradio interface
with gr.Blocks(title="Faulty Calculator", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🧮 Faulty Calculator")
    gr.Markdown("*A calculator with intentional bugs for testing purposes*")

    with gr.Row():
        with gr.Column(scale=2):
            operation = gr.Dropdown(
                choices=["Add", "Subtract", "Multiply", "Divide", "Power", "Square Root", "Percentage"],
                label="Operation",
                value="Add"
            )

            num1 = gr.Number(label="First Number", value=0)
            num2 = gr.Number(label="Second Number", value=0, visible=True)

            with gr.Row():
                calculate_btn = gr.Button("Calculate", variant="primary")
                clear_btn = gr.Button("Clear History")

            result = gr.Textbox(label="Result", interactive=False)

        with gr.Column(scale=1):
            gr.Markdown("### Memory")
            memory_display = gr.Textbox(label="Memory Value", value="0", interactive=False)
            with gr.Row():
                store_btn = gr.Button("Store Result")
                recall_btn = gr.Button("Recall")

            gr.Markdown("### History")
            history_display = gr.Textbox(label="Recent Calculations", lines=8, interactive=False)

    # Event handlers
    operation.change(
        fn=update_visibility,
        inputs=[operation],
        outputs=[num2]
    )

    calculate_btn.click(
        fn=perform_calculation,
        inputs=[operation, num1, num2],
        outputs=[result]
    ).then(
        fn=lambda: calc.get_history(),
        outputs=[history_display]
    )

    store_btn.click(
        fn=lambda r: calc.memory_store(float(r) if r else 0),
        inputs=[result],
        outputs=[memory_display]
    )

    recall_btn.click(
        fn=lambda: calc.memory_recall(),
        outputs=[memory_display]
    )

    clear_btn.click(
        fn=lambda: calc.clear_history(),
        outputs=[history_display]
    )

if __name__ == "__main__":
    demo.launch()
