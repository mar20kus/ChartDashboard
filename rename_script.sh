#!/bin/bash
#	Created:	Wed Oct  1 17:45:58 CEST 2025	by M. Biermaier	on linuxmelon-2
#	Version:	Wed Oct  1 17:50:35 CEST 2025	on linuxmelon-2
#	$Id: $

#	Main.py
#	MainWindow.py
#	ConfigManager.py
#	WebTabWidget.py
#	CardView.py
#	GroupManagerDialog.py
#	requirements.txt
#	config.ini
#	README.md

#	cd_cardview_v2.py
#	cd_config_v2.py
#	cd_configini_v2.txt
#	cd_groupmgr_v2.py
#	cd_main_v2.py
#	cd_mainwindow_v2.py
#	cd_readme_v2.md
#	cd_requirements_v2.txt
#	cd_webtab_v2.py

DEBUG=1

for FILE in cd_*
do
	if [ $DEBUG ]
	then
		printf "%-30s [%s]\n" FILE: "$FILE"
	fi
	
	case $FILE in
		cd_main_v2.py)
			mv "$FILE" Main.py
			echo "Renamed: $FILE -> Main.py"
			;;
		cd_mainwindow_v2.py)
			mv "$FILE" MainWindow.py
			echo "Renamed: $FILE -> MainWindow.py"
			;;
		cd_config_v2.py)
			mv "$FILE" ConfigManager.py
			echo "Renamed: $FILE -> ConfigManager.py"
			;;
		cd_webtab_v2.py)
			mv "$FILE" WebTabWidget.py
			echo "Renamed: $FILE -> WebTabWidget.py"
			;;
		cd_cardview_v2.py)
			mv "$FILE" CardView.py
			echo "Renamed: $FILE -> CardView.py"
			;;
		cd_groupmgr_v2.py)
			mv "$FILE" GroupManagerDialog.py
			echo "Renamed: $FILE -> GroupManagerDialog.py"
			;;
		cd_requirements_v2.txt)
			mv "$FILE" requirements.txt
			echo "Renamed: $FILE -> requirements.txt"
			;;
		cd_configini_v2.txt)
			mv "$FILE" config.ini
			echo "Renamed: $FILE -> config.ini"
			;;
		cd_readme_v2.md)
			mv "$FILE" README.md
			echo "Renamed: $FILE -> README.md"
			;;
		*)
			echo "Unknown file: $FILE"
			;;
	esac
done

# :set ts=4 | set sw=4
# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW