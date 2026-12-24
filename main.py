import argparse
from gap.transform import to_dataframe, export_csv
from gap.api_client import fetch_all_pages
from gap.config import API_KEY
from gap.storage import save_json
import pandas as pd


def parse_args() -> argparse.Namespace: #chay nhanh trong terminal/ du lieu hang ngay
    parser = argparse.ArgumentParser(description="Lấy kết quả gold")
    parser.add_argument("--pages", type=int, default=5, help="Số trang cần lấy (mặc định: 5)")
    parser.add_argument("--limit", type=int, default=100, help="Số bản ghi mỗi trang (mặc định: 100)")
    parser.add_argument("--output-json", default="full_draws.json", help="File JSON đầu ra")
    parser.add_argument("--output-csv", default="gap_results.csv", help="File CSV đầu ra")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    print(f"Bắt đầu lấy {args.pages} trang (limit={args.limit})...")
    all_draws = fetch_all_pages(pages=args.pages, limit=args.limit, API_KEY=API_KEY)
    print(f"Tổng cộng lấy được {len(all_draws)} bản ghi")

    save_json(all_draws, args.output_json)
    print(f"Đã lưu dữ liệu thô vào {args.output_json}")


    df = to_dataframe(all_draws)

    export_csv(df, args.output_csv)

    print(f"Đã lưu {len(df)} dòng kết quả gold vào {args.output_csv}")


if __name__ == "__main__":
    main()


