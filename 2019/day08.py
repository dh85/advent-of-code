from pathlib import Path

WIDTH = 25
HEIGHT = 6


def parse_layers(data: str, width: int, height: int) -> list[str]:
    size = width * height

    if len(data) % size != 0:
        raise ValueError("Incomplete image layer")

    return [
        data[i:i + size]
        for i in range(0, len(data), size)
    ]


def checksum(layers: list[str]) -> int:
    layer = min(layers, key=lambda layer: layer.count("0"))

    return layer.count("1") * layer.count("2")


def decode_image(layers: list[str]) -> str:
    return "".join(
        next((pixel for pixel in pixels if pixel != "2"), "2")
        for pixels in zip(*layers, strict=True)
    )


def render_image(image: str, width: int) -> str:
    pixels = image.translate(str.maketrans({
        "0": " ",
        "1": "█",
        "2": " ",
    }))

    return "\n".join(
        pixels[i:i + width]
        for i in range(0, len(pixels), width)
    )


data = Path("day08.txt").read_text().strip()
layers = parse_layers(data, WIDTH, HEIGHT)

# Part 1
print(checksum(layers))

# Part 2
image = decode_image(layers)
print(render_image(image, WIDTH))
