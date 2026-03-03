from functools import lru_cache, partial, reduce, singledispatch

import operator


# 整数のリストを指定した方法で1つの値にまとめる関数
def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    operations = {
        "add": operator.add,  # 2つの値を足す関数
        "multiply": operator.mul,  # 2つの値をかける関数
        "max": max,  # 大きい方を返す。
        "min": min,  # 小さい方を返す。
    }
    # 辞書にないならエラーを出す。
    if operation not in operations:
        raise ValueError(f"Unsupported operation: {operation}")
    # reduce(関数、リスト)はリストの要素を左からまとめる。
    return reduce(operations[operation], spells)


# partial - 関数の一部の引数を先に決めておく道具
def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    return {
        "fire_enchant": partial(base_enchantment, 50, "fire"),
        "ice_enchant": partial(base_enchantment, 50, "ice"),
        "lightning_enchant": partial(base_enchantment, 50, "lightning"),
    }


# 関数の返り値を保存するもの。maxsizeはキャッシュを何個保存するか。None:上限なし
@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    # 再帰の終了条件
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


# singledispatch - 同じ関数名でも、渡された値によって中身が変わる。
# int - 整数用 str - 文字列
# dispatch.register - 関数最初の引数の形で処理を振り分ける。
def spell_dispatcher() -> callable:
    @singledispatch
    def dispatch(value):
        return f"Unknown spell input: {type(value).__name__}"

    @dispatch.register
    def _(value: int) -> str:
        return f"Damage spell deals {value} damage"

    @dispatch.register
    def _(value: str) -> str:
        return f"Enchantment applied {value}"

    @dispatch.register
    def _(value: list) -> str:
        return f"Multi-cast sequence with {len(value)} spells"

    return dispatch


def main() -> None:
    print()
    print("Testing spell reducer...")

    sample_num = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(sample_num, 'add')}")
    print(f"Product: {spell_reducer(sample_num, 'multiply')}")
    print(f"Max: {spell_reducer(sample_num, 'max')}")
    print()

    print("Testing memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")


if __name__ == "__main__":
    main()
