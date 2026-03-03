# 呼び出すたびに1ずつ増やして返す関数
def mage_counter() -> callable:
    count = 0

    # nonlocal - 上の階層にある同じ名前の変数を書き換える。
    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


# 最初の値を持っておき、呼ぶたびに合計を増やす関数をつくる。
def spell_accumulator(initial_power: int) -> callable:
    total_power = initial_power

    def accumulator(amount: int) -> int:
        nonlocal total_power
        total_power += amount
        return total_power

    return accumulator


# 指定した種類のエンチャント効果を覚えておいて、アイテム名と組み合わせる関数
def enchantment_factory(enchantment_type: str) -> callable:
    def enchanter(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return enchanter


# 外からstorageを触らせずに、storeとrecallだけで値を
# 保存取り出しできる記憶庫の作成
def memory_vault() -> dict[str, callable]:
    storage: dict[str, object] = {}

    def store(key: str, value: object) -> None:
        storage[key] = value

    def recall(key: str) -> object:
        return storage.get(key, "Memory not found")

    return {"store": store, "recall": recall}


def main() -> None:
    print()
    print("Testing mage counter...")

    counter = mage_counter()
    for i in range(1, 4):
        print(f"Call {i}: {counter()}")

    print()
    print("Testing enchantment factory...")

    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")

    print(flaming("Sword"))
    print(frozen("Shield"))


if __name__ == "__main__":
    main()
