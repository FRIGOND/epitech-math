from math import sqrt
from sys import stderr, exit

def arithmetic_mean(nb_values_actual, average_actual, new_value):
    """
    Function to calculate the new average with a new value.
    """
    return ((average_actual * nb_values_actual + new_value) / (nb_values_actual + 1))

def root_mean_square(nb_values, rms_actual, new_value):
    """
    Function to calculate the root mean square.
    """
    final = ((rms_actual ** 2) * nb_values + (new_value ** 2)) / (nb_values + 1)
    return sqrt(final)

def harmonic_mean(nb_values, harmonic_actual, new_value):
    """
    Function to calculate the harmonic mean.
    """
    if (nb_values <= 0) or (harmonic_actual <= 0) or (new_value <= 0):
        stderr.write("Error: nb_values and harmonic_actual cannot be zero for harmonic mean calculation.\n")
        exit(84)
    final = (((1 / harmonic_actual) * nb_values) + (1 / new_value)) / (nb_values + 1)
    return (1 / final)




def dispersion_measures(rms, average):
    """
    Function to calculate the dispersion measures.
    """
    return sqrt((rms ** 2) - (average ** 2))

def first_rms(average, standard_deviation):
    """
    Function to calculate the first root mean square.
    """
    return sqrt((average ** 2) + (standard_deviation ** 2))
