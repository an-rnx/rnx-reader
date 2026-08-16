from utils import const
import numpy as np
import pandas as pd
import scipy.io

class CalculatingTEC:
    def __init__(self):
        self.speed_of_light = const.speed_of_light
        self.K = const.K_1
        self.freq1 = const.freq1
        self.freq2 = const.freq2
        self.h_max = const.h_max
        self.earth_radius = const.earth_radius

        # Предварительные вычисления констант
        self.wavelength1 = self.speed_of_light / self.freq1
        self.wavelength2 = self.speed_of_light / self.freq2
        self.first_part = self.K * ((self.freq1 ** 2 * self.freq2 ** 2) /
                                    (self.freq1 ** 2 - self.freq2 ** 2))

    def calculate_tec(self, phase1, phase2):
        """
        Вычисление TEC для xarray DataArray или numpy массива
        """
        return self.first_part * ((self.wavelength1 * phase1) -
                                  (self.wavelength2 * phase2))

class CalculatingSlantTEC:
    def __init__(self, tec):
        self.TEC = tec
        self.avr_wid = const.avr_wid
        self.start_wind = const.start_wind
        self.stop_wind = const.stop_wind
        self.polyfit_deg = const.polyfit_deg

    def moving_average(self, a, n):
        ret = np.cumsum(a, dtype=float)
        ret[n:] = ret[n:] - ret[:-n]
        return ret / n

    def moving_average_centered(self, a, n):
        return pd.Series(a).rolling(window=n, center=True).mean().to_numpy()

    def calculate_slant_tec(self):
        x = np.arange(self.start_wind, self.stop_wind)
        p = np.polyfit(x, self.TEC, self.polyfit_deg)
        f = np.polyval(p, x)
        tec_det_poly6 = self.TEC - f
        varTEC1 = tec_det_poly6 - self.moving_average(tec_det_poly6, self.avr_wid)
        varTEC2 = tec_det_poly6 - self.moving_average_centered(tec_det_poly6, self.avr_wid)
        return varTEC1, varTEC2

class CalculatingROT:
    def __init__(self, tec, units = None):
        self.TEC = tec
        self.dt = const.dt
        self.units = units

        if self.units is None: # По умолчанию минуты
            self.units = 1
        elif self.units == 'min': # TECU/min
            self.units = 1
        elif self.units == 's': #TECU/сек
            self.units = self.dt

    def calculate_rot(self):
        ROT = np.zeros((len(self.TEC) - self.dt, 1))
        ii = 0
        for i in range(self.dt, len(self.TEC), 1):
            # ROT[ii]=(self.TEC[i]-self.TEC[i-self.dt])/self.dt    #TECU/сек
            ROT[ii] = (self.TEC[i] - self.TEC[i - self.dt]) / self.units  # TECU/min
            ii += 1
        return ROT


class CalculatingROTI:
    def __init__(self, tec, rot):
        self.TEC = tec
        self.ROT = rot
        self.dt = const.dt

    def calculate_roti(self):
        ROTI = np.zeros((len(self.TEC) - 6 * self.dt, 1))
        for i in range(0, len(self.ROT) - 5 * self.dt, 1):
            ROTI[i] = np.std(self.ROT[i:i + 5 * self.dt])
        return ROTI


class CalculatingRMSTEC:
    def __init__(self, tec):
        self.TEC = tec
        self.dt2 = const.dt2

    def calculate_rmstec(self):
        RMSTEC = np.zeros((len(self.TEC) - self.dt2, 1))
        for i in range(0, len(self.TEC) - self.dt2, 1):
            RMSTEC[i] = np.std(self.TEC[i:i + self.dt2])
        return RMSTEC


class CalculatingAATR:
    def __init__(self, tec, mat_lab_file):
        self.TEC = tec
        self.mat_lab_file = mat_lab_file
        self.start_time = const.start_time
        self.stop_time = const.stop_time
        self.dt = const.dt
        self.R_z = const.earth_radius
        self.h_max = const.h_max
        self.st_name = const.st_name

        ipp_data = scipy.io.loadmat(mat_lab_file)
        el = ipp_data[self.st_name]
        self.el_G08 = el[self.start_time * 3600 - 1: self.stop_time * 3600 - 1, 0]  # для G08 в интервале 19:00-20:00

    def calculate_aatr(self):
        AATR = np.zeros((len(self.TEC) - self.dt, 1))
        ii = 0
        for i in range(self.dt, len(self.TEC), 1):
            m_e = 1 / np.sqrt(1 - (((self.R_z / (self.R_z + self.h_max)) * np.cos(self.el_G08[i]))
                                   * ((self.R_z / (self.R_z + self.h_max)) * np.cos(self.el_G08[i]))))
            AATR[ii] = (self.TEC[i] - self.TEC[i - self.dt]) / ((m_e * m_e) * 1)  # TECU/min
            ii += 1
        return AATR