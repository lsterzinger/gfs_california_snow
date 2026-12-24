import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import dynamical_catalog
    import altair as alt
    import marimo as mo
    import xarray as xr
    import pandas as pd
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates


    return dynamical_catalog, mdates, mo, pd, plt


@app.cell
def _(dynamical_catalog, pd):
    ds = dynamical_catalog.open("noaa-gfs-forecast-virtual", chunks=None).isel(init_time=[-1],drop=True)
    ds = ds.assign_coords(time=("lead_time", pd.to_datetime(ds['lead_time'].data + ds['init_time'][0].data, utc=True).tz_convert('US/Pacific')))
    return (ds,)


@app.cell
def _():
    latmax, lonmin = 38.891888, -121.195679
    latmin, lonmax = 39.661531, -119.674072
    return latmax, latmin, lonmax, lonmin


@app.cell
def _(ds):
    ds


@app.cell
def _(ds, pd):
    pd.to_datetime(ds['time'], utc=True).tz_convert('US/Pacific')


@app.cell
def _():
    return


@app.cell
def _(ds, latmax, latmin, lonmax, lonmin):
    ds_i80 = ds.sel(latitude=slice(latmin, latmax), longitude=slice(lonmin, lonmax))
    ds_i80
    return (ds_i80,)


@app.cell
def _(ds_i80, pd):
    t1 = pd.to_datetime(ds_i80['time'])[0]
    t2 = pd.to_datetime(ds_i80['time'])[-1]
    return t1, t2


@app.cell
def _(mo, t1, t2):
    seltime1 = mo.ui.datetime(start=t1, stop=t2,precision='hour')


@app.cell
def _(mo, t1, t2):
    seltime2 = mo.ui.datetime(start=t1, stop=t2)


@app.cell
def _(ds_i80, mdates, plt):
    ax = plt.subplot()
    (ds_i80['precipitation_rate_surface'].mean(['latitude','longitude'])*3600*0.03937008).plot(x='time', ax=ax)
    ax.set_ylabel('Precipitation Rate [liquid inches/hr]')


    myFmt = mdates.DateFormatter('%m/%d %H:%M')
    ax.xaxis.set_major_formatter(myFmt)
    ax.tick_params(axis='x', labelrotation=45)
    plt.setp(ax.get_xticklabels(), ha='right')
    plt.show()


@app.cell
def _(ds_i80):
    ds_i80['lead_time']


app._unparsable_cell(
    r"""
    import leafmap.maplibregl as leafmap
    m = leafmap.Map(
    )
    m.add_draw_control(position="top-left", controls=['polygon'])
    m.add_layer(leafmap.Layer.)
    """,
    name="_",
)


@app.cell
def _():
    return


@app.cell
def _(m):
    m


@app.cell
def _(m):
    # In marimo, put this in a downstream cell:
    features = m.draw_features()

    if features and "features" in features and len(features["features"]) > 0:
        latest = features["features"][-1]
        geom_type = latest.get("geometry", {}).get("type")

        if geom_type == "Polygon":
            # Extract coordinate ring: [[lng, lat], ...]
            coords = latest["geometry"]["coordinates"][0]

            print("Corner Coordinates:")
            for idx, (lng, lat) in enumerate(coords[:-1]):  # Exclude closing vertex
                print(f"  Corner {idx + 1}: Longitude = {lng}, Latitude = {lat}")

            # Compute bounding rectangle
            lons = [pt[0] for pt in coords]
            lats = [pt[1] for pt in coords]

            bbox = {
                "min_lon": min(lons),
                "min_lat": min(lats),
                "max_lon": max(lons),
                "max_lat": max(lats),
            }
            print(f"\nBounding Box: {bbox}")
    else:
        print("Draw a shape on the map above to view corner coordinates.")


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
