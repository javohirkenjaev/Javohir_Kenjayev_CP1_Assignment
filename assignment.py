def read_amount(text):
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(cleaned)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")

    return amount


def sell(stock, tea, amount):
    available = stock[tea]
    if amount > available:
        raise ValueError(f"only {available} left")

    stock[tea] = available - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'tea: amount'")

    tea_raw, amount_raw = parts
    tea = tea_raw.strip().lower()
    amount = read_amount(amount_raw)
    sell(stock, tea, amount)
    return (tea, amount)


def main():
    stock = {"green": 4, "black": 4, "herbal": 3, "fruit": 6}
    sold = {}
    accepted = 0
    rejected = 0


    while True:
        sale = input("Enter a sale: ")
        if sale.strip().lower() == "done":
            break

        try:
            tea, amount = handle_line(stock, sale)
        except ValueError as error:
            rejected += 1
            print(f"{sale} -> {error}")
        except KeyError:
            rejected += 1
            tea_name = sale.split(":", 1)[0].strip().lower()
            print(f"{sale} -> unknown tea '{tea_name}'")
        else:
            sold[tea] = sold.get(tea, 0) + amount
            accepted += 1
            print(f"{sale} -> sold")

    print(f"Accepted sales: {accepted}")
    print(f"Rejected sales: {rejected}")

    if not sold:
        print("Sold: none")
    else:
        print("Sold:")
        for tea, count in sold.items():
            print(f"  {tea}: {count}")

        best_tea = None
        best_count = -1
        for tea, count in sold.items():
            if count > best_count:
                best_count = count
                best_tea = tea

        print(f"Best seller: {best_tea} ({best_count} boxes)")


    out_of_stock = [tea for tea, count in stock.items() if count == 0]
    if out_of_stock:
        print(f"Out of stock: {', '.join(out_of_stock)}")
    else:
        print("Out of stock: none")


if __name__ == "__main__":
    main()