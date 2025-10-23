#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Wed Oct  1 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Wed Oct 15 14:04:36 CEST 2025	on linuxmelon-2
#	$Id: Main.py,v 1.3 2025/10/15 14:00:00 markus Exp $

"""
ChartDashboard - PyQt5 application for managing web chart tabs in groups.

Main entry point for the application.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.3 $"
__date__						= "$Date: 2025/10/15 14:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from MainWindow import MainWindow
#--------------------------------------------------
# Imports ]/*}}}*/


# Constants [/*{{{*/
#--------------------------------------------------
ProgName						= sys.argv[0].split("/")[-1]
STYLESHEET_FILE					= "ChartDashboard.qss"
#--------------------------------------------------
# Constants ]/*}}}*/


# trimCvsString [/*{{{*/
#--------------------------------------------------
def trimCvsString(theString):
	"""Trim Revision, Date, ..."""
	return str(theString).replace("$" "Revision: ", "").replace("$" "Date: ", "").replace(" $", "")
#--------------------------------------------------
# trimCvsString ]/*}}}*/


# main [/*{{{*/
#--------------------------------------------------
def main(theArgs):
	ArgvLen						= len(theArgs)

	for ArgIdx in range(1, ArgvLen):
		Option					= theArgs[ArgIdx]
		if Option == "-v":
			print(ProgName + " " + trimCvsString(__version__ + " " + __date__))
			sys.exit(0)

	# Enable High DPI scaling
	QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
	QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

	app							= QApplication(theArgs)
	app.setApplicationName("ChartDashboard")
	
	# StyleSheet [/*{{{*/
	#--------------------------------------------------
	try:
		StylesheetFile			= open(STYLESHEET_FILE, "r")
		StylesheetLines			= StylesheetFile.readlines()
		StylesheetFile.close()
		StylesheetLinesStr		= "".join(StylesheetLines)
		app.setStyleSheet(StylesheetLinesStr)
		print(f"Loaded stylesheet from: {STYLESHEET_FILE}")
	except IOError:
		print(f"Warning: Could not read Stylesheet from file \"{STYLESHEET_FILE}\".")
	#--------------------------------------------------
	# StyleSheet ]/*}}}*/
	
	mainWindow					= MainWindow()

# M.B. 2025-10-15
	mainWindow.statusBar ().showMessage (trimCvsString (__version__ + ", " + __date__))

	mainWindow.show()
	
	sys.exit(app.exec_())
#--------------------------------------------------
# main ]/*}}}*/


if __name__ == "__main__":
	main(sys.argv)

# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW
