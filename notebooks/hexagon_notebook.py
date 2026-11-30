import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import io

    import marimo as mo

    from png2hexsvg import Orientation, build_svg, load_image

    return Orientation, build_svg, io, load_image, mo


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # marimo notebook for converting a picture into a hexagonal SVG

    ## Personal project in Computer Science Refresher (2026-2027)
    Salwa Azariouh
    """)


@app.cell
def _(mo):
    file = mo.ui.file(filetypes=[".png"], label="Choose a PNG picture")
    file
    return (file,)


@app.cell
def _(file, io, load_image, mo):
    mo.stop(not file.value, mo.md("*Please choose a picture.*"))
    img = load_image(io.BytesIO(file.contents()))
    img
    return (img,)


@app.cell
def _(mo):
    mo.md("""
    * Parameters available: size of hexagons in pixels and hexagon orientation
    """)


@app.cell
def _(Orientation, img, mo):
    w, h = img.size
    # sqrt(3) × size ≤ min(w, h), thus size constraint possible (1.8 ~sqrt(3))
    max_size = int(min(w, h) / 1.8)

    size = mo.ui.slider(1, max_size, value=min(1, max_size), label="Hexagon size")
    orientation = mo.ui.radio(
        options={"Flat top": Orientation.FLAT, "Pointy top": Orientation.POINTY},
        value="Flat top",
        label="Orientation",
        inline=True,
    )
    mo.vstack([size, orientation])
    return max_size, orientation, size


@app.cell
def _(build_svg, img, mo, orientation, size):
    svg = build_svg(img, size.value, orientation.value)
    mo.vstack([
        mo.Html(svg),
        mo.download(data=svg.encode(), filename="output.svg", label="Download SVG"),
    ])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Comparing two conversions

    The same picture is converted twice, each with its own hexagon size and
    orientation.
    """)


@app.cell
def _(Orientation, max_size, mo):
    options = {"Flat top": Orientation.FLAT, "Pointy top": Orientation.POINTY}

    size_a = mo.ui.slider(2, max_size, value=min(10, max_size), label="Size A")
    orientation_a = mo.ui.radio(options=options, value="Flat top",
                                label="Orientation A", inline=True)
    size_b = mo.ui.slider(2, max_size, value=min(20, max_size), label="Size B")
    orientation_b = mo.ui.radio(options=options, value="Pointy top",
                                label="Orientation B", inline=True)

    mo.hstack([
        mo.vstack([size_a, orientation_a]),
        mo.vstack([size_b, orientation_b]),
    ])
    return orientation_a, orientation_b, size_a, size_b


@app.cell
def _(build_svg, img, mo, orientation_a, orientation_b, size_a, size_b):
    svg_a = build_svg(img, size_a.value, orientation_a.value)
    svg_b = build_svg(img, size_b.value, orientation_b.value)
    mo.hstack([mo.Html(svg_a), mo.Html(svg_b)])


if __name__ == "__main__":
    app.run()
