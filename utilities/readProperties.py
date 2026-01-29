# This file reads the common data available in config.ini and passes to tests

import configparser
# create object for RawConfigParser class to access its methods

config = configparser.RawConfigParser
config.read(".\\configurations\\config.ini")



