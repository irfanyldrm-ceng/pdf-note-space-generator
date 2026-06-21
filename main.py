import argparse

from converter import add_note_space


def main():
    parser = argparse.ArgumentParser(
        description="PDF sayfalarına boş not alanı ekler."
    )

    parser.add_argument(
        "input",
        help="Dönüştürülecek PDF dosyası. Örnek: input.pdf"
    )

    parser.add_argument(
        "output",
        help="Oluşturulacak PDF dosyası. Örnek: output.pdf"
    )

    parser.add_argument(
        "--side",
        choices=["right", "left", "top", "bottom"],
        default="right",
        help="Boş alan yönü. Seçenekler: right, left, top, bottom"
    )

    parser.add_argument(
        "--ratio",
        type=float,
        default=1.0,
        help="Boş alan oranı. Örnek: 0.5, 1, 1.5, 2"
    )

    parser.add_argument(
        "--paper",
        choices=["blank", "lined", "grid", "dots"],
        default="blank",
        help="Boş alan tipi. Seçenekler: blank, lined, grid, dots"
    )

    parser.add_argument(
        "--spacing",
        type=float,
        default=20,
        help="Çizgi, kare veya nokta aralığı. Örnek: 20"
    )

    parser.add_argument(
        "--color",
        default="#BFBFBF",
        help="Çizgi, kare veya nokta rengi. Örnek: #BFBFBF"
    )

    args = parser.parse_args()

    add_note_space(
        input_path=args.input,
        output_path=args.output,
        side=args.side,
        ratio=args.ratio,
        paper_type=args.paper,
        spacing=args.spacing,
        pattern_color=args.color
    )

    print(f"PDF başarıyla oluşturuldu: {args.output}")


if __name__ == "__main__":
    main()