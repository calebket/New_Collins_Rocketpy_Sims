from rocketpy import Environment

# Info regarding launch site
FAR_env = Environment(latitude=31.0498, longitude=117.5473, elevation=2750)

# Set the date and time of the launch
import datetime
tomorrow = datetime.date.today() + datetime.timedelta(days=1)
FAR_env.set_date(
    (tomorrow.year, tomorrow.month, tomorrow.day, 12)
)  # Hour given in UTC time

# Set the atmospheric model to use
FAR_env.set_atmospheric_model(type="Forecast", file="GFS")

# See what the weather looks like
FAR_env.info()