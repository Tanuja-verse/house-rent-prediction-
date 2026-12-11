
from django import forms

class RentPredictionForm(forms.Form):

    LOCATION_CHOICES = [
        ("Whitefield", "Whitefield"),
        ("Electronic City", "Electronic City"),
        ("HSR Layout", "HSR Layout"),
        ("Koramangala", "Koramangala"),
        ("BTM Layout", "BTM Layout"),
        ("Indiranagar", "Indiranagar"),
        ("JP Nagar", "JP Nagar"),
        ("Marathahalli", "Marathahalli"),
        ("Hebbal", "Hebbal"),
        ("Yelahanka", "Yelahanka"),
        ("Banashankari", "Banashankari"),
        ("Rajajinagar", "Rajajinagar"),
        ("Sarjapur Road", "Sarjapur Road"),
        ("Bellandur", "Bellandur"),
        ("Jayanagar", "Jayanagar"),
    ]

    location = forms.ChoiceField(choices=LOCATION_CHOICES)

    area_sqft = forms.IntegerField(
        min_value=250,
        max_value=1200,
        label="Area (sq. ft.)"
    )

    furnishing = forms.ChoiceField(choices=[
        ("Unfurnished", "Unfurnished"),
        ("Semi-Furnished", "Semi-Furnished"),
        ("Furnished", "Furnished"),
    ])

    floor_number = forms.IntegerField(min_value=0)
    total_floors = forms.IntegerField(min_value=1)

    building_age = forms.IntegerField(min_value=0)

    bathrooms = forms.ChoiceField(choices=[
        (1, "1 Bathroom"),
        (2, "2 Bathrooms"),
    ])

    parking = forms.ChoiceField(choices=[
        ("Yes", "Yes"),
        ("No", "No"),
    ])

    metro_distance_km = forms.FloatField(
        min_value=0,
        label="Distance to Metro (KM)"
    )

    property_type = forms.ChoiceField(choices=[
        ("Apartment", "Apartment"),
        ("Independent House", "Independent House"),
    ])
