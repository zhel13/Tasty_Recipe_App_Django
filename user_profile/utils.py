from user_profile.models import Profile


def get_user_profile():
    return Profile.objects.first()