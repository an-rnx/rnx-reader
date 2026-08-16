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


dtlim1=datetime(2026, 2, 20, 0, 0)
dtlim2=datetime(2026, 2, 20, 2, 0)

path = get_path_to_rinex()
converted_data = conv_rnx(file=path, dtlim1=dtlim1, dtlim2=dtlim2, sat_sys=sat_sys)

liii = []
for s in converted_data:
    if s == 'L1C' or s == 'L2W':
        # print(s)
        # for c in converted_data[s]:
        #     print('     ',c)

        a = converted_data[s].sel(sv=converted_data[s].sv.values)
        liii.append(a)
        # print(a)

# print(liii[0].sel(sv=converted_data.sv.values))

by_sat = []
for part in liii:
    # print('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa')
    for i in converted_data.sv.values:
        # print('+++++++++++++++              ',part.sel(sv=i))
        one_sat_data = part.sel(sv=i)
        by_sat.append(one_sat_data)


# print('==================================================g')
# print(by_sat)
# print('==================================================g')
# print('satellite:', by_sat[0].sv.values, '\n', 'values:', by_sat[0].values)
# print('==================================================g')

calc_tec = CalculatingTEC()



result_freq_dict = {}

for satt in by_sat:
    sat_name_and_number = satt.sv.values
    sat_values = satt.values
    freq = satt.name
    print('frequency:', freq, ' satellite:', sat_name_and_number, '\n', 'values:', sat_values)
    if freq not in result_freq_dict:
        result_freq_dict[freq] = {}
    result_freq_dict[freq][str(sat_name_and_number)] = sat_values
print(result_freq_dict)


L1_data = result_freq_dict.get('L1C', {})
L2_data = result_freq_dict.get('L2W', {})

tec_results = {}

# Расчет ПЭС для каждого спутника
for satellite in L1_data.keys():
    if satellite in L2_data:  # проверяем, что данные есть для обеих частот
        L1_values = L1_data[satellite]
        L2_values = L2_data[satellite]

        # Расчет ПЭС
        tec = calc_tec.calculate_tec(L1_values, L2_values)
        tec_results[satellite] = tec

        print(f"Спутник {satellite}: ПЭС рассчитана, количество точек: {len(tec)}")



multiple_sat = MultipleSatellitesPlotting(converted_data.time, tec_results)
multiple_sat.multiple_satellites()