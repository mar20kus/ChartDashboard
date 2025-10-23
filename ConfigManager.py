#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Wed Oct  1 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Wed Oct  1 00:00:00 CEST 2025	on ubuntu-HP
#	$Id: ConfigManager.py,v 1.1 2025/10/01 22:00:00 markus Exp $

"""
ConfigManager - Handles INI file configuration for tab groups and URLs.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.1 $"
__date__						= "$Date: 2025/10/01 22:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
import configparser
import os
#--------------------------------------------------
# Imports ]/*}}}*/


# ConfigManager [/*{{{*/
#--------------------------------------------------
class ConfigManager:
	"""Manages configuration loading and saving from INI file."""

	def __init__(self, configFile="config.ini"):
		"""Initialize ConfigManager with config file path."""
		self.configFile			= configFile
		self.config				= configparser.ConfigParser()
		self.groups				= {}
		
		if os.path.exists(configFile):
			self.loadConfig()
		else:
			self.createDefaultConfig()

	# loadConfig [/*{{{*/
	#--------------------------------------------------
	def loadConfig(self):
		"""Load configuration from INI file."""
		self.config.read(self.configFile)
		self.groups				= {}
		
		# Parse groups and tabs
		currentGroup			= None
		
		for section in self.config.sections():
			if section.startswith("Group") and "." not in section:
				groupId			= section
				groupName		= self.config.get(section, "name", fallback=section)
				rows			= self.config.getint(section, "rows", fallback=2)
				cols			= self.config.getint(section, "cols", fallback=2)
				
				self.groups[groupId] = {
					"name": groupName,
					"rows": rows,
					"cols": cols,
					"tabs": []
				}
				currentGroup	= groupId
			
			elif section.startswith("Group") and "." in section:
				# Tab within a group
				parts			= section.split(".", 1)
				groupId			= parts[0]
				
				if groupId in self.groups:
					tabConfig	= {
						"title": self.config.get(section, "title", fallback="Untitled"),
						"url": self.config.get(section, "url", fallback=""),
						"refresh": self.config.getint(section, "refresh", fallback=0)
					}
					self.groups[groupId]["tabs"].append(tabConfig)
	#--------------------------------------------------
	# loadConfig ]/*}}}*/

	# saveConfig [/*{{{*/
	#--------------------------------------------------
	def saveConfig(self):
		"""Save current configuration to INI file."""
		self.config				= configparser.ConfigParser()
		
		for groupId, groupData in self.groups.items():
			# Save group section
			self.config.add_section(groupId)
			self.config.set(groupId, "name", groupData["name"])
			self.config.set(groupId, "rows", str(groupData["rows"]))
			self.config.set(groupId, "cols", str(groupData["cols"]))
			
			# Save tabs
			for idx, tabData in enumerate(groupData["tabs"], 1):
				tabSection		= f"{groupId}.Tab{idx}"
				self.config.add_section(tabSection)
				self.config.set(tabSection, "title", tabData["title"])
				self.config.set(tabSection, "url", tabData["url"])
				self.config.set(tabSection, "refresh", str(tabData["refresh"]))
		
		with open(self.configFile, "w") as f:
			self.config.write(f)
	#--------------------------------------------------
	# saveConfig ]/*}}}*/

	# createDefaultConfig [/*{{{*/
	#--------------------------------------------------
	def createDefaultConfig(self):
		"""Create default configuration."""
		self.groups				= {
			"Group1": {
				"name": "Example Group",
				"rows": 2,
				"cols": 2,
				"tabs": [
					{
						"title": "Example Chart",
						"url": "http://localhost:8000",
						"refresh": 60
					}
				]
			}
		}
		self.saveConfig()
	#--------------------------------------------------
	# createDefaultConfig ]/*}}}*/

	# getGroups [/*{{{*/
	#--------------------------------------------------
	def getGroups(self):
		"""Return all groups."""
		return self.groups
	#--------------------------------------------------
	# getGroups ]/*}}}*/

	# addGroup [/*{{{*/
	#--------------------------------------------------
	def addGroup(self, groupName, rows=2, cols=2):
		"""Add a new group."""
		# Find next available group ID
		groupNum				= 1
		while f"Group{groupNum}" in self.groups:
			groupNum			+= 1
		
		groupId					= f"Group{groupNum}"
		self.groups[groupId]	= {
			"name": groupName,
			"rows": rows,
			"cols": cols,
			"tabs": []
		}
		self.saveConfig()
		return groupId
	#--------------------------------------------------
	# addGroup ]/*}}}*/

	# deleteGroup [/*{{{*/
	#--------------------------------------------------
	def deleteGroup(self, groupId):
		"""Delete a group."""
		if groupId in self.groups:
			del self.groups[groupId]
			self.saveConfig()
			return True
		return False
	#--------------------------------------------------
	# deleteGroup ]/*}}}*/

	# renameGroup [/*{{{*/
	#--------------------------------------------------
	def renameGroup(self, groupId, newName):
		"""Rename a group."""
		if groupId in self.groups:
			self.groups[groupId]["name"] = newName
			self.saveConfig()
			return True
		return False
	#--------------------------------------------------
	# renameGroup ]/*}}}*/

	# updateGroupGrid [/*{{{*/
	#--------------------------------------------------
	def updateGroupGrid(self, groupId, rows, cols):
		"""Update grid size for a group."""
		if groupId in self.groups:
			self.groups[groupId]["rows"] = rows
			self.groups[groupId]["cols"] = cols
			self.saveConfig()
			return True
		return False
	#--------------------------------------------------
	# updateGroupGrid ]/*}}}*/

	# addTabToGroup [/*{{{*/
	#--------------------------------------------------
	def addTabToGroup(self, groupId, title, url, refresh=0):
		"""Add a tab to a group."""
		if groupId in self.groups:
			tabConfig			= {
				"title": title,
				"url": url,
				"refresh": refresh
			}
			self.groups[groupId]["tabs"].append(tabConfig)
			self.saveConfig()
			return True
		return False
	#--------------------------------------------------
	# addTabToGroup ]/*}}}*/

	# removeTabFromGroup [/*{{{*/
	#--------------------------------------------------
	def removeTabFromGroup(self, groupId, tabIndex):
		"""Remove a tab from a group."""
		if groupId in self.groups and 0 <= tabIndex < len(self.groups[groupId]["tabs"]):
			self.groups[groupId]["tabs"].pop(tabIndex)
			self.saveConfig()
			return True
		return False
	#--------------------------------------------------
	# removeTabFromGroup ]/*}}}*/

#--------------------------------------------------
# ConfigManager ]/*}}}*/


# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW
