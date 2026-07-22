def calculate_bmi(height_m: float, weight_kg: float) -> float:
    return weight_kg / (height_m ** 2)


def bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "過輕"
    elif bmi < 24:
        return "正常"
    elif bmi < 27:
        return "過重"
    else:
        return "肥胖"


def read_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  ⚠ 請輸入數字，例如 1.75\n")
            continue
        if value <= 0:
            print("  ⚠ 數值必須大於 0，請重新輸入\n")
            continue
        return value


def main() -> None:
    print("=" * 30)
    print("       BMI 計算機")
    print("=" * 30)

    height = read_positive_float("請輸入身高（公尺，例如 1.75）：")
    weight = read_positive_float("請輸入體重（公斤，例如 68）：")

    bmi = calculate_bmi(height, weight)
    category = bmi_category(bmi)

    print("-" * 30)
    print(f"你的 BMI 為：{bmi:.1f}")
    print(f"體位分類：{category}")
    print("-" * 30)


if __name__ == "__main__":
    main()