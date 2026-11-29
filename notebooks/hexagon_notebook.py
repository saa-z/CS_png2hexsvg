import marimo

__generated_with = "0.25.1"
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
    return


@app.cell
def _(mo):
    file = mo.ui.file(filetypes=[".png"], label="Choose a PNG picture")
    file
    return (file,)


@app.cell(hide_code=True)
def _(file, io, load_image, mo):
    mo.stop(not file.value, mo.md("*Please choose a picture.*"))
    img = load_image(io.BytesIO(file.contents()))
    img
    return (img,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    * Parameters available: size of hexagons in pixels and hexagon orientation
    """)
    return


@app.cell(hide_code=True)
def _(Orientation, mo):
    size = mo.ui.slider(5, 100, value=10, label="Hexagon size (px)")
    orientation = mo.ui.radio(
        options={"Flat top": Orientation.FLAT, "Pointy top": Orientation.POINTY},
        value="Flat top",
        inline=True,
        label="Hexagon orientation",
    )
    mo.hstack([size, orientation], justify="start")
    return orientation, size


@app.cell
def _(build_svg, img, mo, orientation, size):
    try:
        svg = build_svg(img, size.value, orientation.value)
    except ValueError as error:
        mo.stop(True, mo.md(f"*{error}*"))
    mo.vstack([
        mo.Html(svg),
        mo.download(data=svg.encode(), filename="output.svg", label="Download SVG"),
    ])
    return


@app.cell
def _():
    # todo: adding the same image with 2 sizes to compare
    return


@app.cell
def _():
    # todo: for an image with hexagons, finding the hexagon size beforehand
    return


if __name__ == "__main__":
    app.run()