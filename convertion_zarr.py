import xarray as xr
from pathlib import Path

# Chemins
fichier_nc = "C:/Users/Hp/Desktop/Webmapping/temperature.nc"
dossier_zarr = "C:/Users/Hp/Desktop/Webmapping/mes_donnees_zarr"

print("⚡ Conversion rapide NC → Zarr...")

# Conversion directe
ds = xr.open_dataset(fichier_nc)
ds.to_zarr(dossier_zarr, consolidated=True)

print(f"✅ Conversion terminée!")
print(f"📁 Votre Zarr est ici: {dossier_zarr}")
print(f"📊 Données converties: {dict(ds.dims)}")