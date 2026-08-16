import georinex as gr
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import scipy.io
import zipfile
from io import StringIO

import cProfile
import pstats
from functools import wraps


from utils.const import *
from utils.unzipper import UnzipRNX
from utils.plots import Plotting, MultipleSatellitesPlotting
from maths.calculating import *



def profile_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        profiler = cProfile.Profile()
        profiler.enable()

        result = func(*args, **kwargs)

        profiler.disable()

        # Вывод результатов
        stream = StringIO()
        stats = pstats.Stats(profiler, stream=stream)
        stats.sort_stats('cumulative')
        stats.print_stats()
        print(stream.getvalue())

        return result

    return wrapper


def unzip_rnx_files():
    """
    Из папки 'rinexfiles' вытаскиваем архив и извлекаем его
    :return: сырой rinex-файл В ПЕРЕМЕННОЙ unzipped_files
    """
    os.chdir('rinexfiles')
    path_to_zip = os.getcwd()
    files = UnzipRNX(path_to_zip)
    unzipped_files = files.unzip_rinex()
    # print(x.decode('utf8'))
    return unzipped_files


def conv_rnx(file, dtlim1 = None, dtlim2 = None, sat_sys = None):
    # Если я захочу читать содержимое прямо из файла, не открывая его
    # file = StringIO(raw_rnx.decode('utf8'))

    if dtlim1 is None:
        dtlim1 = datetime(2026, 2, 20, 0, 0)
    if dtlim2 is None:
        dtlim2 = datetime(2026, 2, 20, 6, 0)
    if sat_sys is None:
        sat_sys = 'G'

    converted_rnx = gr.load(file,
                            tlim = (
                                dtlim1,
                                dtlim2
                                ),
                            use = sat_sys
                            )
    return converted_rnx


def get_project_root():
    return os.path.dirname(os.path.abspath(__file__))


def get_path_to_rinex():
    root_dir = get_project_root()
    rinex_dir = os.path.join(root_dir, 'rinexfiles')

    if not os.path.exists(rinex_dir):
        raise FileNotFoundError(f"Папка 'rinexfiles' не найдена в {root_dir}")

    files = os.listdir(rinex_dir)
    if not files:
        raise FileNotFoundError(f"Папка 'rinexfiles' пуста")

    file_name = files[0]
    path_to_zip = os.path.join(rinex_dir, file_name)
    return path_to_zip


def get_path_to_matlab():
    root_dir = get_project_root()
    matlab_dir = os.path.join(root_dir, 'matlabfiles')

    if not os.path.exists(matlab_dir):
        raise FileNotFoundError(f"Папка 'matlabfiles' не найдена в {root_dir}")

    files = os.listdir(matlab_dir)
    if not files:
        raise FileNotFoundError(f"Папка 'matlabfiles' пуста")

    file_name = files[0]
    path_to_matlab = os.path.join(matlab_dir, file_name)
    return path_to_matlab




path = get_path_to_rinex()
converted_data = conv_rnx(file=path, dtlim1=dtlim1, dtlim2=dtlim2, sat_sys=sat_sys)
print(converted_data)


# df = converted_data.to_dataframe()

# with open(f'df_{sat_sys}_for_{dtlim1.strftime('%d.%m.%y')}-{dtlim2.strftime('%d.%m.%y')}.txt', 'w', encoding='utf-8') as file:
#     file.write(df.to_string(max_colwidth=None))

# for s in converted_data:
#     print(s)
#     for c in converted_data[s]:
#         print('     ',c)
#     print()
#     a = converted_data[s].sel(sv=converted_data[s].sv.values)
#     print('+++++++++++++++++++',a)
#
# b = converted_data['L1C'].sel(sv='G27', time=datetime(2026, 2, 20, 0, 0, 30))
# print(b)



for l1 in l1_list:
    for l2 in l2_list:

        L1=converted_data[l1].sel(sv=sat)
        L2=converted_data[l2].sel(sv=sat)

        #======================Post-processing



        # ПЭС основной
        calc_tec = CalculatingTEC()
        tec = calc_tec.calculate_tec(L1.values, L2.values)

        # Наклонный ПЭС
        # calc_slant_tec = CalculatingSlantTEC(tec=tec)
        # var_tec_moving_average, var_tec_centered_moving_average = calc_slant_tec.calculate_slant_tec()

        # # ROT
        # calc_rot = CalculatingROT(tec=tec, units='min')
        # rot = calc_rot.calculate_rot()

        # ROTI
        # calc_roti = CalculatingROTI(tec=tec, rot=rot)
        # roti = calc_roti.calculate_roti()

        # RMSTEC
        # calc_rmstec = CalculatingRMSTEC(tec=tec)
        # rmstec = calc_rmstec.calculate_rmstec()

        # AATR
        # path_to_matlab = get_path_to_matlab()
        # calc_aatr = CalculatingAATR(tec=tec, mat_lab_file=path_to_matlab)
        # aatr = calc_aatr.calculate_aatr()

        # Рисунки
        plots = Plotting(obs = converted_data.time,
                         TEC = tec,
                         # varTEC1=var_tec_moving_average,
                         # varTEC2=var_tec_centered_moving_average,
                         # ROT=rot,
                         # ROTI=roti,
                         # RMSTEC=rmstec,
                         # AATR=aatr,
                         l1=l1,
                         l2=l2,
                         )
        plots.classic_TEC()
        # plots.dual_phase_TEC()
        # plots.rot_TEC()
        # plots.roti_TEC()
        # plots.rms_TEC()
        # plots.aatr_TEC()
        plots.show()

        # path = get_path_to_rinex()
        # ipp_data= scipy.io.loadmat(r'C:\Users\Ardor\PycharmProjects\PythonProject\rinex_reader\src\matlabfiles\IPP_GPS_30042020.mat')
        # el = ipp_data['el_sat_KZN2']
        #
        # path_to_matlab = get_path_to_matlab()
        # gf_data = scipy.io.loadmat(path_to_matlab)
        # gfff = gf_data['el_sat_KZN2']
        # # calc_aatr = CalculatingAATR(tec=tec, mat_lab_file=path_to_matlab)
        # # aatr = calc_aatr.calculate_aatr()
        # print()

