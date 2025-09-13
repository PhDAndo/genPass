from django import forms


class PasswordForm(forms.Form):
    length = forms.IntegerField(label="Longeur", min_value=8, max_value=64, initial=16)
    use_upper = forms.BooleanField(label="Inclure majuscules", required=False, initial=True)
    use_digits = forms.BooleanField(label="Inclure chiffres", required=False, initial=True)
    use_symbols = forms.BooleanField(label="Inclure symboles", required=False, initial=True)
    avoid_ambig = forms.BooleanField(label="Eviter caractères ambigus (Il1O0)", required=False, initial=True)
    number = forms.IntegerField(label="Nombre de mot de passe", min_value=1, max_value=20, initial=1)
    copy_clipboard = forms.BooleanField(label="Copier le premier mot de passe dans le presse papier (serveur)", required=False)

