import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cfeature


lon_min, lon_max = -95, -75
lat_min, lat_max = 24, 34
cs = 12 #The channel
bas = 5  #The band

channel = [1,2,3,4,5,6,7,8,9,10]
band = [1,2,3,4,5]
ghz_list = [91.655,114.50,115.95,116.65,117.25,117.80,118.24,118.58,184.41,186.51,190.31,204.8]


file = 'C:/Users/kiki1/Downloads/' \
    'TROPICS03.URAD.L2A.Orbit01457.V01-24.ST20230830-082141.ET20230830-095701.CT20240812-172807.nc'

C = xr.open_dataset(file, decode_times = False)

hr = C.Hour
mins = C.Minute



TB = C.brightness_temperature[cs - 1]
lat = C.latitude[bas - 1, :, :]
lon = C.longitude[bas - 1, :, :]


print(hr[550].data, mins[550].data)


# Mask out lines that wrap around the globe (plotting artifact)
mask = (lon > 179) | (lon < -179) | (lat > 89)
masked_atemp = np.ma.array(TB, mask=mask)

# ---- Plot the Data ----
fig = plt.figure(figsize=(20, 12))
ax = plt.axes(projection=ccrs.PlateCarree())


levels = np.linspace(170,300,100)
level_ticks = np.arange(170, 300, 15)
cmap=plt.get_cmap('jet')

contours = ax.contourf(lon, lat, masked_atemp, levels,
                        cmap=cmap,vmin=min(levels), vmax=max(levels), extend='both')

#Colorbar
clb = plt.colorbar(contours, orientation='horizontal', extend='neither',
                  ticks=level_ticks, shrink=0.7, drawedges=True, pad=0.15)
clb.ax.xaxis.set_label_position('top')
clb.set_label(label='Unified Resolution Brightness Temperature at channel '+ str(cs) +' (' + str(ghz_list[cs-1]) + ' GHz) in K',size=12,labelpad=7.25)#*



# Add coastlines and map features
ax.coastlines(resolution="50m", linewidth=0.8)
ax.add_feature(cfeature.BORDERS, linestyle=":")
ax.add_feature(cfeature.STATES, linestyle=":", edgecolor="gray")

# Gridlines
tr = ax.gridlines(crs=ccrs.PlateCarree(), draw_labels=True, linewidth=0.5,
                  color='#555555', alpha=0.5, linestyle='--')
tr.top_labels = False
tr.right_labels = False
ax.set_extent([lon_max, lon_min, lat_min, lat_max])

plt.show()












