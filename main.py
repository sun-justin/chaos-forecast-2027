import os

LINE = "By March 2027 a gallon of milk hits $11, the checkout line wraps past the dairy aisle, and the cashier shrugs: 'Declined — everyone's is.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
