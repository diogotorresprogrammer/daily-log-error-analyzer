from additional_module import count_error_lines


def main() -> None:
    log_path = "logs.txt"
    total_errors,by_day_dict = count_error_lines(log_path)
    print("Total ERROR lines:", total_errors)
    for d in sorted(by_day_dict):
        print(f"{d}: {by_day_dict[d]}")


if __name__ == "__main__":
    main()
