# spell1,spell2に2つの関数を渡す -> combinedを1回呼ぶと両方実行される。
def spell_combiner(spell1: callable, spell2: callable) -> callable:
    # args - 位置引数を受け取る。kwargs - キーワード引数を受け取る。
    def combined(*args, **kwargs):
        # 受け取った引数を使って、両方実行。
        return (spell1(*args, **kwargs), spell2(*args, **kwargs))

    return combined


# ある関数の戻り値を、指定した倍率で強くする関数
# base_spell - 元になる関数 multiplier - 何倍
def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def amplified(*args, **kwargs):
        return base_spell(*args, **kwargs) * multiplier

    return amplified


# 条件を満たしたときだけ新しい関数を作る。
def conditional_caster(condition: callable, spell: callable) -> callable:
    def caster(*args, **kwargs):
        # True - 関数発動 False - 発動せず文字列返す
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"

    return caster


# 複数の関数を順番に実行し、その結果をまとめて返す新しい関数を作る。
def spell_sequence(spells: list[callable]) -> callable:
    def sequencer(*args, **kwargs):
        return [spell(*args, **kwargs) for spell in spells]

    return sequencer


def fireball(target: str) -> str:
    return f"Fireball hits {target}"


def heal(target: str) -> str:
    return f"Heals {target}"


def damage_spell(power: int) -> int:
    return power


def main() -> None:
    print()
    print("Testing spell combiner...")

    # 2つの呪文の合体と実行
    combined_spell = spell_combiner(fireball, heal)
    combined_result = combined_spell("Dragon")

    print(f"Combined spell result: {combined_result[0]}, {combined_result[1]}")
    print()

    print("Testing power amplifier...")

    # ダメージ3倍
    damage_3x = power_amplifier(damage_spell, 3)
    print(f"Original: {damage_spell(10)}, Amplified: {damage_3x(10)}")


if __name__ == "__main__":
    main()
