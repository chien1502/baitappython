class Formatter:
    @staticmethod
    def format_currency(amount):
        return f"{amount:,.0f} VND"

    @staticmethod
    def format_title(title):
        return f"\n{'='*30}\n{title.upper()}\n{'='*30}"
