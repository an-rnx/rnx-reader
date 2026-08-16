import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from utils.const import dt, dt2, dpi, sat, st_name

class Plotting:
    def __init__(self, obs, TEC=None, varTEC1=None, varTEC2=None, ROT=None, ROTI=None, RMSTEC=None, AATR=None, l1=None, l2=None):
        self.obs = obs
        self.TEC = TEC
        self.varTEC1 = varTEC1
        self.varTEC2 = varTEC2
        self.ROT = ROT
        self.ROTI = ROTI
        self.RMSTEC = RMSTEC
        self.AATR = AATR
        self.l1 = l1
        self.l2 = l2


    def classic_TEC(self):
        fig = plt.figure(dpi = dpi, figsize = (1920 / dpi, 1080/ dpi) )
        plt.plot(self.obs.time, self.TEC,  color = mcolors.CSS4_COLORS['aqua'], linestyle = '-',
                 label = f'dual phase {self.l1}, {self.l2}')
        plt.xlabel('time (UTC)')
        plt.ylabel(f'relative slant TEC {sat},TECU')
        plt.legend(loc='upper center')
        plt.title(f'TEC {sat}')

    #вариации ПЭС по двухчастотной фазовой комбинации
    def dual_phase_TEC(self):
        fig = plt.figure(dpi = dpi, figsize = (1920 / dpi, 1080/ dpi) )
        plt.plot(self.obs.time, self.varTEC1,  color = mcolors.CSS4_COLORS['yellow'], linestyle = '-', label = 'varTEC1')
        plt.plot(self.obs.time, self.varTEC2,  color = mcolors.CSS4_COLORS['purple'], linestyle = '-', label = 'varTEC2')
        plt.xlabel('time (UTC)')
        plt.ylabel(f'variation TEC {sat},TECU')
        plt.legend(loc='upper center')
        plt.title(f'variation TEC {sat}')


    # ROT
    def rot_TEC(self):
        fig = plt.figure(dpi = dpi, figsize = (1920 / dpi, 1080/ dpi) )
        plt.plot(self.obs.time[0:-dt], self.ROT,  color = mcolors.CSS4_COLORS['crimson'], linestyle = '-', label = 'ROT')
        plt.xlabel('time (UTC)')
        plt.ylabel(f'ROT {sat},TECU/min')
        plt.legend(loc='upper center')
        plt.title(f'ROT TEC {sat}')

    #ROTI
    def roti_TEC(self):
        fig = plt.figure(dpi = dpi, figsize = (1920 / dpi, 1080/ dpi) )
        plt.plot(self.obs.time[0:-6*dt], self.ROTI,  color = mcolors.CSS4_COLORS['indigo'], linestyle = '-', label = 'ROTI')
        plt.xlabel('time (UTC)')
        plt.ylabel(f'ROTI {sat},TECU/min')
        plt.legend(loc='upper center')
        plt.title(f'ROTI TEC {sat}')

    #RMSTEC
    def rms_TEC(self):
        fig = plt.figure(dpi = dpi, figsize = (1920 / dpi, 1080/ dpi) )
        plt.plot(self.obs.time[0:-dt2], self.RMSTEC,  color = mcolors.CSS4_COLORS['turquoise'], linestyle = '-', label = 'RMSTEC')
        plt.xlabel('time (UTC)')
        plt.ylabel(f'RMSTEC {sat},TECU/min')
        plt.legend(loc='upper center')
        plt.title(f'RMSTEC TEC {sat}')


    #AATR
    def aatr_TEC(self):
        fig = plt.figure(dpi = dpi, figsize = (1920 / dpi, 1080/ dpi) )
        plt.plot(self.obs.time[0:-dt], self.AATR,  color = mcolors.CSS4_COLORS['tomato'], linestyle = '-', label = f'AATR {sat}-{st_name}')
        plt.xlabel('time (UTC)')
        plt.ylabel(f'AATR {sat}-{st_name},TECU/min')
        plt.legend(loc='upper center')
        plt.title(f'AATR along line-of-sigth {sat}-{st_name}')

    def show(self):
        # plt.savefig()
        plt.show()
        plt.close()


class MultipleSatellitesPlotting:
    def __init__(self, obs, data_dict):
        """
        data_dict: словарь {название_спутника: значения_ПЭС}
        """
        self.obs = obs
        self.data_dict = data_dict

    def multiple_satellites(self):
        plt.figure(dpi=dpi, figsize=(1920 / dpi, 1080 / dpi))

        for satellite, tec_values in self.data_dict.items():
            # Убираем лишние символы из названия спутника, если они есть
            sat_name = satellite.strip("[]'")  # если название в формате "['G04']"
            # или sat_name = satellite  # если название уже в формате "G04"

            plt.plot(self.obs.time, tec_values, label=sat_name, marker='o', markersize=3)

        plt.title('Relative Slant TEC для различных спутников')
        plt.xlabel('Time')
        plt.ylabel('Relative Slant TEC, TECU')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.show()

