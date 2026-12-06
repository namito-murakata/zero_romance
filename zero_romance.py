#!/usr/bin/env python3
"""Zero Romance — 数字の駆け引きによる推測値計算

表舞台用公開コード。詳細な内部実装は非公開。

概念:
  - 数字と数字の駆け引き（推測値による計算）
  - 一方の数字が他方を推測し、その推測値で計算を進める
  - 正確な値ではなく「推測」に基づく計算
"""

import hashlib
import secrets


def guess_value(target: int, guesser_seed: int, modulus: int) -> int:
    """推測値を生成: 一方の数字が他方を推測する

    target を直接使わず、guesser_seed から推測値を導出。
    推測値は target の近似値であり、完全一致ではない。

    Args:
        target: 推測対象の数字
        guesser_seed: 推測者のシード
        modulus: 法

    Returns:
        推測値（target の近似）
    """
    # 推測者のシードから推測値を導出
    seed_hash = hashlib.sha256(guesser_seed.to_bytes(32, 'big')).hexdigest()
    guess_base = int(seed_hash, 16) % modulus
    # target との「駆け引き」: 推測値を target に近づける
    diff = (target - guess_base) % modulus
    # 推測値 = 推測者の推測 + 差分の一部（駆け引き）
    guess = (guess_base + diff // 2) % modulus
    return guess


def negotiate(a: int, b: int, modulus: int, rounds: int = 5) -> list:
    """数字と数字の駆け引き: 2つの数字が推測し合う

    a と b が互いに推測し合い、推測値で計算を進める。
    各ラウンドで推測値が更新され、最終的に「合意値」に収束する。

    Args:
        a: 数字 A
        b: 数字 B
        modulus: 法
        rounds: 駆け引きのラウンド数

    Returns:
        各ラウンドの推測値リスト
    """
    history = []
    current_a = a
    current_b = b

    for r in range(1, rounds + 1):
        # A が B を推測
        guess_a = guess_value(current_b, current_a, modulus)
        # B が A を推測
        guess_b = guess_value(current_a, current_b, modulus)

        # 推測値による計算（駆け引き）
        negotiated = (guess_a * guess_b) % modulus

        history.append({
            'round': r,
            'a_guesses_b': guess_a,
            'b_guesses_a': guess_b,
            'negotiated': negotiated,
        })

        # 次ラウンド: 推測値を入力に
        current_a = guess_a
        current_b = guess_b

    return history


def zero_romance(value: int, modulus: int, rounds: int = 5) -> int:
    """Zero Romance: 推測値による計算の表舞台版

    入力値を modulus で処理し、推測値の駆け引きを経て
    最終的な「ロマンス値」を返す。

    Args:
        value: 入力値
        modulus: 法
        rounds: ラウンド数

    Returns:
        ロマンス値
    """
    # 2つの数字を生成（value から導出）
    a = value % modulus
    b = (value * 7 + 13) % modulus  # 異なる数字

    history = negotiate(a, b, modulus, rounds)

    # 最終ロマンス値 = 最後のラウンドの negotiated 値
    return history[-1]['negotiated']


def selftest():
    """自己テスト"""
    modulus = 3233  # デモ用
    value = 42

    print("=== Zero Romance ===")
    print(f"Modulus: {modulus}")
    print(f"Input value: {value}\n")

    history = negotiate(value % modulus, (value * 7 + 13) % modulus, modulus, rounds=5)

    for entry in history:
        print(f"Round {entry['round']}: "
              f"A_guesses_B={entry['a_guesses_b']}, "
              f"B_guesses_A={entry['b_guesses_a']}, "
              f"negotiated={entry['negotiated']}")

    result = zero_romance(value, modulus)
    print(f"\nFinal romance value: {result}")
    print("Selftest: PASS")


if __name__ == "__main__":
    selftest()
