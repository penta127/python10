# powerを降順に並び替える関数
def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    # 1,並び替え対象 2,何を基準に並べるか 3,True=降順 False=昇順
    sort_list = sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True,
    )
    return sort_list


# 指定した最小パワー以上のメイジを抽出して返す関数。
def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    # filter(条件関数、対象) - Trueのものだけ残す
    power_list = list(filter(lambda num: num["power"] >= min_power, mages))
    return power_list


# 各呪文名の前後に装飾文字をつける関数
def spell_transformer(spells: list[str]) -> list[str]:
    # map(関数、対象) - 要素を同じ処理をし、変換した結果を返す。
    tramsformer_list = list(map(lambda spell: f"* {spell} *", spells))
    return tramsformer_list


def mage_stats(mages: list[dict]) -> dict:
    max_power = 0
    min_power = 0
    total_power = 0
    avg_power = 0

    if not mages:
        avg_power = 0.0
    else:
        # max() - 最大値を返す関数
        max_power = max(mages, key=lambda mage: mage["power"])["power"]
        # min() - 最小値を返す関数
        min_power = min(mages, key=lambda mage: mage["power"])["power"]
        # sum() - 合計値を返す関数
        total_power = sum(map(lambda mage: mage["power"], mages))
        avg_power = round(total_power / len(mages), 2)

    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power,
    }


def main() -> None:
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Ancient Tome", "power": 70, "type": "book"},
    ]

    print("Testing artifact sorter...")

    sorted_artifacts = artifact_sorter(artifacts)
    first_artifact = sorted_artifacts[0]
    second_artifact = sorted_artifacts[1]
    print(
        f"{first_artifact['name']} ({first_artifact['power']} power) "
        f"comes before {second_artifact['name']} "
        f"({second_artifact['power']} power)"
    )

    print()
    print("Testing spell transformer...")

    spells = ["fireball", "heal", "shield"]
    print(" ".join(spell_transformer(spells)))


if __name__ == "__main__":
    main()
