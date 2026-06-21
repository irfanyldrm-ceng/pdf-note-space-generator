import fitz  # PyMuPDF


def parse_color(color_value):
    """
    Hex renk kodunu PyMuPDF RGB formatına çevirir.
    Örnek:
    #BFBFBF -> (0.75, 0.75, 0.75)
    """

    if isinstance(color_value, tuple):
        return color_value

    if not isinstance(color_value, str):
        return (0.75, 0.75, 0.75)

    color_value = color_value.strip().lstrip("#")

    if len(color_value) == 3:
        color_value = "".join([char * 2 for char in color_value])

    if len(color_value) != 6:
        return (0.75, 0.75, 0.75)

    try:
        r = int(color_value[0:2], 16) / 255
        g = int(color_value[2:4], 16) / 255
        b = int(color_value[4:6], 16) / 255
        return (r, g, b)
    except ValueError:
        return (0.75, 0.75, 0.75)


def draw_note_pattern(
    page,
    note_rect,
    paper_type="blank",
    spacing=20,
    pattern_color="#BFBFBF"
):
    """
    Boş not alanına çizgili, kareli veya noktalı desen çizer.
    """

    if paper_type == "blank":
        return

    color = parse_color(pattern_color)
    line_width = 0.3

    x0 = note_rect.x0
    y0 = note_rect.y0
    x1 = note_rect.x1
    y1 = note_rect.y1

    margin = 12

    usable_x0 = x0 + margin
    usable_y0 = y0 + margin
    usable_x1 = x1 - margin
    usable_y1 = y1 - margin

    shape = page.new_shape()

    if paper_type == "lined":
        y = usable_y0

        while y <= usable_y1:
            shape.draw_line(
                fitz.Point(usable_x0, y),
                fitz.Point(usable_x1, y)
            )
            y += spacing

        shape.finish(
            color=color,
            width=line_width
        )
        shape.commit()

    elif paper_type == "grid":
        y = usable_y0

        while y <= usable_y1:
            shape.draw_line(
                fitz.Point(usable_x0, y),
                fitz.Point(usable_x1, y)
            )
            y += spacing

        x = usable_x0

        while x <= usable_x1:
            shape.draw_line(
                fitz.Point(x, usable_y0),
                fitz.Point(x, usable_y1)
            )
            x += spacing

        shape.finish(
            color=color,
            width=line_width
        )
        shape.commit()

    elif paper_type == "dots":
        # Noktalıda çok küçük aralık PDF'i aşırı yavaşlatır.
        if spacing < 14:
            spacing = 14

        dot_size = 1.1

        y = usable_y0

        while y <= usable_y1:
            x = usable_x0

            while x <= usable_x1:
                dot_rect = fitz.Rect(
                    x - dot_size / 2,
                    y - dot_size / 2,
                    x + dot_size / 2,
                    y + dot_size / 2
                )

                shape.draw_rect(dot_rect)
                x += spacing

            y += spacing

        shape.finish(
            color=color,
            fill=color,
            width=0.1
        )
        shape.commit()

    else:
        raise ValueError(
            "paper_type sadece blank, lined, grid veya dots olabilir."
        )


def add_note_space(
    input_path: str,
    output_path: str,
    side: str = "right",
    ratio: float = 1.0,
    paper_type: str = "blank",
    spacing: float = 20,
    pattern_color: str = "#BFBFBF",
    progress_callback=None
):
    """
    PDF sayfalarının yanına, üstüne veya altına boş not alanı ekler.

    side:
        right, left, top, bottom

    ratio:
        1.0 = orijinal sayfa kadar boş alan
        0.5 = yarım sayfa kadar boş alan
        2.0 = iki sayfa kadar boş alan

    paper_type:
        blank, lined, grid, dots
    """

    if ratio <= 0:
        raise ValueError("ratio 0'dan büyük olmalı.")

    if spacing <= 0:
        raise ValueError("spacing 0'dan büyük olmalı.")

    if side not in ["right", "left", "top", "bottom"]:
        raise ValueError("side sadece right, left, top veya bottom olabilir.")

    if paper_type not in ["blank", "lined", "grid", "dots"]:
        raise ValueError(
            "paper_type sadece blank, lined, grid veya dots olabilir."
        )

    source_pdf = fitz.open(input_path)
    output_pdf = fitz.open()

    try:
        total_pages = len(source_pdf)

        if total_pages == 0:
            raise ValueError("PDF içinde sayfa bulunamadı.")

        for page_index in range(total_pages):
            original_page = source_pdf[page_index]
            original_rect = original_page.rect

            old_width = original_rect.width
            old_height = original_rect.height

            if side == "right":
                empty_width = old_width * ratio

                new_width = old_width + empty_width
                new_height = old_height

                target_rect = fitz.Rect(
                    0,
                    0,
                    old_width,
                    old_height
                )

                note_rect = fitz.Rect(
                    old_width,
                    0,
                    new_width,
                    old_height
                )

            elif side == "left":
                empty_width = old_width * ratio

                new_width = old_width + empty_width
                new_height = old_height

                target_rect = fitz.Rect(
                    empty_width,
                    0,
                    empty_width + old_width,
                    old_height
                )

                note_rect = fitz.Rect(
                    0,
                    0,
                    empty_width,
                    old_height
                )

            elif side == "bottom":
                empty_height = old_height * ratio

                new_width = old_width
                new_height = old_height + empty_height

                target_rect = fitz.Rect(
                    0,
                    0,
                    old_width,
                    old_height
                )

                note_rect = fitz.Rect(
                    0,
                    old_height,
                    old_width,
                    new_height
                )

            elif side == "top":
                empty_height = old_height * ratio

                new_width = old_width
                new_height = old_height + empty_height

                target_rect = fitz.Rect(
                    0,
                    empty_height,
                    old_width,
                    empty_height + old_height
                )

                note_rect = fitz.Rect(
                    0,
                    0,
                    old_width,
                    empty_height
                )

            new_page = output_pdf.new_page(
                width=new_width,
                height=new_height
            )

            draw_note_pattern(
                page=new_page,
                note_rect=note_rect,
                paper_type=paper_type,
                spacing=spacing,
                pattern_color=pattern_color
            )

            new_page.show_pdf_page(
                target_rect,
                source_pdf,
                page_index
            )

            if progress_callback is not None:
                progress_callback(page_index + 1, total_pages)

        output_pdf.save(
            output_path,
            garbage=4,
            deflate=True,
            clean=True
        )

    finally:
        output_pdf.close()
        source_pdf.close()