import math


def generate_geo_grid(center_lat: float, center_lng: float, grid_size: int = 5, spacing_km: float = 1.0):
    """Generate a square grid of (lat, lng) coordinates around a center business pin."""
    if grid_size % 2 == 0:
        raise ValueError("grid_size must be an odd number (e.g., 3, 5, 7).")

    half = grid_size // 2
    lat_step = spacing_km / 111.32
    lng_step = spacing_km / (111.32 * math.cos(math.radians(center_lat)))

    points = []
    for row in range(-half, half + 1):
        for col in range(-half, half + 1):
            lat = round(center_lat + (row * lat_step), 6)
            lng = round(center_lng + (col * lng_step), 6)
            points.append((lat, lng))
    return points


if __name__ == "__main__":
    # Example: Faisalabad center coordinates
    grid = generate_geo_grid(center_lat=31.4504, center_lng=73.1350, grid_size=5, spacing_km=1.0)
    print(f"Generated {len(grid)} Geo-Grid pins:")
    for idx, coords in enumerate(grid, start=1):
        print(f"Pin {idx:02d}: {coords[0]}, {coords[1]}")
