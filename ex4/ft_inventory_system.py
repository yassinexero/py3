import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = dict()
    for arg in args:
        try:
            parts: list[str] = arg.split(":")
            item: str = parts[0]
            quantity: int = int(parts[1])
            inventory.update({item: quantity})
        except (ValueError, IndexError):
            print(
                f"Warning: '{arg}' is not valid "
                f"(use item:quantity format), skipping."
            )
    return inventory


def get_total_items(inventory: dict[str, int]) -> int:
    return sum(inventory.values())


def get_most_abundant(inventory: dict[str, int]) -> str:
    most: str = ""
    highest: int = -1
    for item, qty in inventory.items():
        if qty > highest:
            highest = qty
            most = item
    return most


def get_least_abundant(inventory: dict[str, int]) -> str:
    least: str = ""
    lowest: int = -1
    for item, qty in inventory.items():
        if lowest == -1 or qty < lowest:
            lowest = qty
            least = item
    return least


def sort_by_quantity(inventory: dict[str, int]) -> list[tuple[str, int]]:
    items: list[tuple[str, int]] = list(inventory.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[j][1] > items[i][1]:
                items[i], items[j] = items[j], items[i]
    return items


def categorize_items(inventory: dict[str, int]) -> dict[str, dict[str, int]]:
    categories: dict[str, dict[str, int]] = {
        "scarce": dict(),
        "moderate": dict(),
    }
    for item, qty in inventory.items():
        if qty <= 3:
            categories["scarce"].update({item: qty})
        else:
            categories["moderate"].update({item: qty})
    return categories


def get_restock_needed(inventory: dict[str, int]) -> list[str]:
    restock: list[str] = []
    for item in inventory.keys():
        if inventory.get(item) == 1:
            restock.append(item)
    return restock


def display_inventory(inventory: dict[str, int]) -> None:
    print("=== Inventory System Analysis ===")
    total: int = get_total_items(inventory)
    print(f"Total items in inventory: {total}")
    print(f"Unique item types: {len(inventory)}")

    print("\n=== Current Inventory ===")
    for item, qty in sort_by_quantity(inventory):
        unit_label: str = "unit" if qty == 1 else "units"
        percentage: float = (qty / total) * 100
        print(f"{item}: {qty} {unit_label} ({percentage:.1f}%)")

    print("\n=== Inventory Statistics ===")
    most: str = get_most_abundant(inventory)
    least: str = get_least_abundant(inventory)
    print(f"Most abundant: {most} ({inventory.get(most)} units)")
    print(f"Least abundant: {least} ({inventory.get(least)} unit)")

    print("\n=== Item Categories ===")
    categories: dict[str, dict[str, int]] = categorize_items(inventory)
    for category, items in categories.items():
        if items:
            print(f"{category.capitalize()}: {items}")

    print("\n=== Management Suggestions ===")
    restock: list[str] = get_restock_needed(inventory)
    if restock:
        print(f"Restock needed: {', '.join(restock)}")
    else:
        print("All items sufficiently stocked.")

    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {', '.join(inventory.keys())}")
    values = ", ".join(str(v) for v in inventory.values())
    print(f"Dictionary values: {values}")
    print(f"Sample lookup - 'sword' in inventory: {'sword' in inventory}")


if __name__ == "__main__":
    args: list[str] = sys.argv[1:]

    if len(args) == 0:
        print("No inventory provided.")
        print("Usage: python3 ft_inventory_system.py sword:1 potion:5 ...")
    else:
        inventory: dict[str, int] = parse_inventory(args)
        if inventory:
            display_inventory(inventory)
        else:
            print("No valid inventory items could be parsed.")
