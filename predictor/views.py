from django.shortcuts import render

# Create your views here.

import joblib
import pandas as pd

from pathlib import Path
from django.conf import settings
from django.shortcuts import render

from .forms import RentPredictionForm
from .models import PredictionRecord


def home(request):
    form = RentPredictionForm()
    return render(request, "predictor/home.html", {
        "form": form
    })


def predict_rent(request):

    if request.method == "POST":

        form = RentPredictionForm(request.POST)

        if form.is_valid():

            values = form.cleaned_data

            # Load trained model
            model_path = Path(settings.BASE_DIR) / "ml" / "rent_model.joblib"
            model = joblib.load(model_path)

            # Prepare user input
            input_data = {
                "location": values["location"],
                "area_sqft": values["area_sqft"],
                "furnishing": values["furnishing"],
                "floor_number": values["floor_number"],
                "total_floors": values["total_floors"],
                "building_age": values["building_age"],
                "bathrooms": int(values["bathrooms"]),
                "parking": values["parking"],
                "metro_distance_km": values["metro_distance_km"],
                "property_type": values["property_type"],
            }

            # Convert input into DataFrame
            input_df = pd.DataFrame([input_data])

            # Predict rent
            prediction = model.predict(input_df)[0]

            predicted_rent = round(max(0, prediction))

            # Save prediction in database
            PredictionRecord.objects.create(
                **input_data,
                predicted_rent=predicted_rent
            )

            return render(
                request,
                "predictor/result.html",
                {
                    "rent": predicted_rent,
                    "details": input_data
                }
            )

        return render(request, "predictor/home.html", {
            "form": form
        })

    return render(request, "predictor/home.html", {
        "form": RentPredictionForm()
    })


def history(request):

    records = PredictionRecord.objects.all()[:50]

    return render(
        request,
        "predictor/history.html",
        {"records": records}
    )
