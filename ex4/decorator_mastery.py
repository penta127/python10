from functools import wraps

import time

# @wraps(func) を付けると、@spell_timerのような感じでやることができる。


def spell_timer(func: callable) -> callable:
    # 関数を実行して、かかった時間を表示する。
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")

        # 開始時刻を記録する。
        start = time.perf_counter()
        # 元の関数を実行する。
        result = func(*args, **kwargs)
        # 終了時刻を記録する。
        end = time.perf_counter()

        print(f"Spell completed in {end - start:.3f} seconds")
        return result

    # wrapper を返す。
    return wrapper


def power_validator(min_power: int) -> callable:
    # 最低 power をチェックするデコレータを作る。
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # keyword 引数から power を取得する。
            power = kwargs.get("power")

            # 取得できない場合は先頭引数を確認する。
            if power is None and args and isinstance(args[0], int):
                power = args[0]

            # それでも取れない場合は3番目の引数を確認する。
            if power is None and len(args) >= 3 and isinstance(args[2], int):
                power = args[2]

            # power が不足しているか不明なら失敗を返す。
            if power is None or power < min_power:
                return "Insufficient power for this spell"
            # 条件を満たしたときだけ元の関数を実行する。
            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> callable:
    # 失敗した呼び出しを最大回数まで再実行する。
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 1回目から上限回数まで順に試す。
            for attempt in range(1, max_attempts + 1):
                try:
                    # 成功したら結果を返す。
                    return func(*args, **kwargs)
                except Exception:
                    # 最終試行で失敗したら失敗メッセージを返す。
                    if attempt == max_attempts:
                        return (
                            "Spell casting failed after "
                            f"{max_attempts} attempts"
                        )
                    # 次の試行に進む前に、再試行することを表示する。
                    print(
                        "Spell failed, retrying... "
                        f"(attempt {attempt}/{max_attempts})"
                    )
            # ループを抜けた場合に備えて失敗文を返す。
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        # 先頭と末尾の空白を取り除く。
        stripped = name.strip()
        # 長さと文字種の条件を満たすかを返す。
        return len(stripped) >= 3 and all(
            char.isalpha() or char.isspace() for char in stripped
        )

    # power が 10 未満のときはデコレータ側で失敗メッセージを返す。
    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball() -> str:
    # 少し待機して、計測時間が表示されるようにする。
    time.sleep(0.101)
    return "Fireball cast!"


if __name__ == "__main__":
    print("Testing spell timer...")
    print(f"Result: {fireball()}")
    print()
    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Aeris"))
    print(MageGuild.validate_mage_name("R2D2"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))
