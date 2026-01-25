# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

"""Additional utility methods used in the notebooks."""

import os

import geopandas as gpd
import pandas as pd
from shapely.geometry import Point
from vibe_core.data.core_types import gen_guid


def create_geojson_file_from_point(
    list_of_points: list[Point], labels: list[int], prompt_ids: list[int], storage_dirpath: str
) -> tuple[str, gpd.GeoDataFrame, str]:
    """Create a geojson file from a list of points, labels, and prompt_ids."""
    file_name_prefix = gen_guid()
    df = pd.DataFrame({"geometry": list_of_points, "label": labels, "prompt_id": prompt_ids})

    gdf = gpd.GeoDataFrame(df, geometry="geometry", crs="EPSG:4326")  # type: ignore

    gdf.to_file(
        os.path.join(storage_dirpath, f"{file_name_prefix}_geometry_collection.geojson"),
        driver="GeoJSON",
    )

    op_points_filepath = f"/mnt/{file_name_prefix}_geometry_collection.geojson"
    return op_points_filepath, gdf, file_name_prefix
