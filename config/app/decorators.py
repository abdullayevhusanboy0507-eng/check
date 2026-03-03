from django.shortcuts import redirect, get_object_or_404

from .models import Car

def login_not_required():
    def decorator(func):
        def _wrapped(request):
            if request.user.is_authenticated:
                return redirect('home')

            return func(request)

        return _wrapped

    return decorator


def permission_required(perm: str | None = None):
    def decorator(func):
        def _wrapped(request, pk):
            car = get_object_or_404(Car, pk=pk)

            is_owner = car.owner_id == request.user.id

            if perm:
                staff_allowed = request.user.has_perms([perm])

            else:
                staff_allowed = request.user.is_staff

            if not (is_owner or staff_allowed):
                return redirect('detail', pk=car.pk)

            return func(request, pk)

        return _wrapped

    return decorator