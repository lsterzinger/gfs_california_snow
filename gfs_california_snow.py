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
    import numpy as np
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates


    return dynamical_catalog, mdates, mo, np, pd, plt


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


@app.cell
def _(ds_i80, mo, pd):
    range = mo.ui.date_range.from_series(pd.to_datetime(ds_i80['time'].to_series()),)
    range
    return (range,)


@app.cell
def _(pd, range):
    d1, d2 = pd.to_datetime(range.value).tz_localize('US/Pacific')
    return d1, d2


@app.cell
def _(d1, d2, ds_i80, mdates, plt):
    precip_plot = plt.subplot()
    (ds_i80['average_precipitation_rate_surface'].sel(time=slice(d1, d2)).mean(['latitude','longitude'])).plot(x='time', ax=precip_plot)
    precip_plot.set_ylabel('Precipitation Rate [liquid inches/hr]')


    myFmt = mdates.DateFormatter('%m/%d %H:%M')
    precip_plot.xaxis.set_major_formatter(myFmt)
    precip_plot.tick_params(axis='x', labelrotation=45)
    plt.setp(precip_plot.get_xticklabels(), ha='right')
    plt.show()
    return (myFmt,)


@app.cell
def _(d1, d2, ds_i80, myFmt, np, plt):
    fig, (precip_plot, wind_plot) = plt.subplots(2,1, sharex=True)

    (ds_i80['average_precipitation_rate_surface'].sel(time=slice(d1, d2)).mean(['latitude','longitude'])*3600*0.03937008*10).plot(x='time', ax=precip_plot, label='Precip Rate')
    (ds_i80['snow_thickness_surface'].sel(time=slice(d1, d2)).mean(['latitude','longitude'])*3.28*12).diff('lead_time').plot(x='time', ax=precip_plot, label='Accumulation Rate')
    precip_plot.set_ylabel('[inches/hr]')


    (np.sqrt(ds_i80['wind_u_10m']**2 + ds_i80['wind_v_10m']**2).sel(time=slice(d1, d2)).mean(['latitude','longitude'])*2.236936).plot(x='time', ax=wind_plot, label="Sustained")
    (ds_i80['wind_gust_surface'].sel(time=slice(d1, d2)).mean(['latitude','longitude'])*2.236936).plot(x='time', ax=wind_plot, label='Gust')

    wind_plot.set_title('')
    precip_plot.set_title('')

    wind_plot.set_ylabel('Wind Speed [mph]]')

    wind_plot.xaxis.set_major_formatter(myFmt)
    wind_plot.tick_params(axis='x', labelrotation=45)
    plt.setp(wind_plot.get_xticklabels(), ha='right')
    precip_plot.legend()
    wind_plot.legend()
    plt.tight_layout()
    plt.show()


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
