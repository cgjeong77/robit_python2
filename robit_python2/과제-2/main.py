from pathlib import Path

import matplotlib.pyplot as plt


def get_battery_status(battery):
    """배터리 잔량에 따른 상태를 반환한다."""
    if battery >= 60:
        return "Enough"
    elif battery >= 20:
        return "Warning"
    else:
        return "Charge Needed"


def get_bar_color(battery):
    """배터리 상태에 따른 막대 색상을 반환한다."""
    if battery >= 60:
        return "seagreen"
    elif battery >= 20:
        return "orange"
    else:
        return "crimson"


def print_robot_status(robots):
    """각 로봇의 배터리 정보와 상태를 출력한다."""
    print("=== Robot Battery Status ===")

    for robot in robots:
        name = robot["name"]
        battery = robot["battery"]
        status = get_battery_status(battery)

        print(f"{name}: {battery}% - {status}")


def calculate_average_battery(robots):
    """전체 로봇의 평균 배터리 잔량을 계산한다."""
    total = sum(robot["battery"] for robot in robots)
    return total / len(robots)


def create_battery_chart(robots):
    """로봇별 배터리 잔량 그래프를 생성하고 이미지로 저장한다."""
    names = [robot["name"] for robot in robots]
    batteries = [robot["battery"] for robot in robots]
    colors = [get_bar_color(battery) for battery in batteries]

    average = calculate_average_battery(robots)

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        names,
        batteries,
        color=colors,
        edgecolor="black"
    )

    # 배터리 상태 기준선
    plt.axhline(
        y=60,
        linestyle="--",
        linewidth=1,
        label="Enough 기준: 60%"
    )

    plt.axhline(
        y=20,
        linestyle="--",
        linewidth=1,
        label="Charge 기준: 20%"
    )

    # 평균 배터리 표시
    plt.axhline(
        y=average,
        linestyle=":",
        linewidth=2,
        label=f"Average: {average:.1f}%"
    )

    # 막대 위에 배터리 수치 표시
    for bar, battery in zip(bars, batteries):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            battery + 2,
            f"{battery}%",
            ha="center",
            fontsize=11
        )

    plt.title("Robot Battery Monitoring System")
    plt.xlabel("Robot Name")
    plt.ylabel("Battery Level (%)")
    plt.ylim(0, 110)
    plt.legend()
    plt.grid(axis="y", linestyle=":", alpha=0.4)
    plt.tight_layout()

    # main2.py와 같은 폴더에 이미지 저장
    save_path = Path(__file__).resolve().parent / "robot_battery_chart.png"
    plt.savefig(save_path, dpi=300)

    print(f"\nChart saved: {save_path.name}")

    plt.show()


def main():
    robots = [
        {"name": "Robot-A", "battery": 85},
        {"name": "Robot-B", "battery": 52},
        {"name": "Robot-C", "battery": 17},
        {"name": "Robot-D", "battery": 73},
        {"name": "Robot-E", "battery": 34}
    ]

    print_robot_status(robots)

    average = calculate_average_battery(robots)
    print(f"\nAverage battery: {average:.1f}%")

    create_battery_chart(robots)


if __name__ == "__main__":
    main()