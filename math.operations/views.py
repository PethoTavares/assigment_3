from django.shortcuts import render

def math_form(request):
    if request.method == "POST":
        x = int(request.POST.get("x"))
        y = int(request.POST.get("y"))
        z = int(request.POST.get("z"))

        steps = {}

        x1 = x + y
        steps["x += y"] = x1

        x2 = x1 - z
        steps["x -= z"] = x2

        x3 = x2 * y
        steps["x *= y"] = x3

        x4 = x3 % z if z != 0 else "undefined"
        steps["x %= z"] = x4

        x5 = x3 / z if z != 0 else "undefined"
        steps["x /= z"] = x5

        final = (x5 if isinstance(x5, (int, float)) else 0) + y + z
        steps["Final result"] = final

        return render(request, "results.html", {"steps": steps})

    return render(request, "math_form.html")
