from datetime import datetime

# Физические константы
speed_of_light = 299792458.0
K_1 = 1 / 40.308e16
h_max=250000 #максимум слоя в метрах
earth_radius=6378137

# Спутник
sat_sys = 'G'
sat = 'G08'

# Коды частот
# l1_list = ['L1C', 'L1L']
# l2_list = ['L2S', 'L2W']
# l1_list = ['L1C']
# l2_list = ['L2P', 'L2C']
# l1_list = ['L1C', 'L1X']
# l2_list = ['L2W', 'L2X']
l1_list = ['L1C', 'L1P']
l2_list = ['L2C', 'L2P']

# Интервал времени
dtlim1=datetime(2020, 4, 30, 18, 0)
dtlim2=datetime(2020, 4, 30, 18, 10)

# Частоты L1 и L2
# GPS
freq1 = 1575.42e6
freq2 = 1227.60e6
# GLONASS
# k_liter = 1
# freq1 = (1602 + k_liter * 0.5625) * 1000000
# freq2 = (1246 + k_liter * 0.4375) * 1000000


# Временные окна
dt=60
dt2=100
avr_wid=601
start_wind = 1.
stop_wind = 3601.
polyfit_deg = 6 # степень полинома

# Разрешение картинки
dpi = 150

# AATR
start_time = 18
stop_time = 19
st_name = 'el_sat_KZN2'