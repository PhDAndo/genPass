from django.shortcuts import render
from .forms import PasswordForm
from .utils import generate_password


def gen_passwords_views(request):
    generated = []
    form = PasswordForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        length = form.cleaned_data["length"]
        use_upper = form.cleaned_data["use_upper"]
        use_digits = form.cleaned_data["use_digits"]
        use_symbols = form.cleaned_data["use_symbols"]
        avoid_ambig = form.cleaned_data["avoid_ambig"]
        number = form.cleaned_data["number"]

        for _ in range(number):
            generated.append(generate_password(
                length=length,
                use_upper=use_upper,
                use_digits=use_digits,
                use_symbols=use_symbols,
                avoid_ambiguous=avoid_ambig
            ))
    
    return render(request, "pass/gen.html", {"form": form, "generated": generated})

