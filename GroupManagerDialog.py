#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Wed Oct  1 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Wed Oct  1 00:00:00 CEST 2025	on ubuntu-HP
#	$Id: GroupManagerDialog.py,v 1.3 2025/10/03 13:00:00 markus Exp $

"""
GroupManagerDialog - Dialog for managing tab groups and tabs.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.3 $"
__date__						= "$Date: 2025/10/03 13:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
							 QListWidget, QLabel, QInputDialog, QMessageBox,
							 QGroupBox, QFormLayout, QLineEdit, QSpinBox,
							 QTableWidget, QTableWidgetItem, QHeaderView)
from PyQt5.QtCore import Qt, QSettings
#--------------------------------------------------
# Imports ]/*}}}*/


# GroupManagerDialog [/*{{{*/
#--------------------------------------------------
class GroupManagerDialog(QDialog):
	"""Dialog for managing groups and tabs."""

	def __init__(self, configManager, parent=None):
		"""
		Initialize GroupManagerDialog.
		
		Args:
			configManager: ConfigManager instance
			parent: Parent widget
		"""
		super().__init__(parent)
		
		self.configManager		= configManager
		self.currentGroupId		= None
		
		self.initUI()
		self.loadGroups()

	# initUI [/*{{{*/
	#--------------------------------------------------
	def initUI(self):
		"""Initialize user interface."""
		self.setWindowTitle("Manage Tab Groups")
		
		# Load saved geometry or use default
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		geometry				= settings.value("GroupManagerDialog/geometry")
		if geometry:
			self.restoreGeometry(geometry)
		else:
			self.setGeometry(200, 200, 800, 600)
		
		layout					= QHBoxLayout()
		
		# Left panel: Groups
		leftPanel				= self.createGroupPanel()
		layout.addWidget(leftPanel, 1)
		
		# Right panel: Tabs
		rightPanel				= self.createTabPanel()
		layout.addWidget(rightPanel, 2)
		
		# Bottom buttons
		buttonLayout			= QHBoxLayout()
		
		closeButton				= QPushButton("Close")
		closeButton.clicked.connect(self.accept)
		buttonLayout.addStretch()
		buttonLayout.addWidget(closeButton)
		
		mainLayout				= QVBoxLayout()
		mainLayout.addLayout(layout)
		mainLayout.addLayout(buttonLayout)
		
		self.setLayout(mainLayout)
	#--------------------------------------------------
	# initUI ]/*}}}*/

	# createGroupPanel [/*{{{*/
	#--------------------------------------------------
	def createGroupPanel(self):
		"""Create group management panel."""
		groupBox				= QGroupBox("Tab Groups")
		layout					= QVBoxLayout()
		
		# Group list
		self.groupListWidget	= QListWidget()
		self.groupListWidget.itemSelectionChanged.connect(self.onGroupSelectionChanged)
		layout.addWidget(self.groupListWidget)
		
		# Group buttons
		buttonLayout			= QHBoxLayout()
		
		addGroupButton			= QPushButton("Add Group")
		addGroupButton.clicked.connect(self.addGroup)
		buttonLayout.addWidget(addGroupButton)
		
		renameGroupButton		= QPushButton("Rename")
		renameGroupButton.clicked.connect(self.renameGroup)
		buttonLayout.addWidget(renameGroupButton)
		
		deleteGroupButton		= QPushButton("Delete")
		deleteGroupButton.clicked.connect(self.deleteGroup)
		buttonLayout.addWidget(deleteGroupButton)
		
		layout.addLayout(buttonLayout)
		
		groupBox.setLayout(layout)
		return groupBox
	#--------------------------------------------------
	# createGroupPanel ]/*}}}*/

	# createTabPanel [/*{{{*/
	#--------------------------------------------------
	def createTabPanel(self):
		"""Create tab management panel."""
		groupBox				= QGroupBox("Tabs in Selected Group")
		layout					= QVBoxLayout()
		
		# Tab list
		self.tabListWidget		= QListWidget()
		self.tabListWidget.itemDoubleClicked.connect(self.editTab)
		layout.addWidget(self.tabListWidget)
		
		# Tab buttons
		buttonLayout			= QHBoxLayout()
		
		addTabButton			= QPushButton("Add Tab")
		addTabButton.clicked.connect(self.addTab)
		buttonLayout.addWidget(addTabButton)
		
		editTabButton			= QPushButton("Edit Tab")
		editTabButton.clicked.connect(self.editTab)
		buttonLayout.addWidget(editTabButton)
		
		deleteTabButton			= QPushButton("Delete Tab")
		deleteTabButton.clicked.connect(self.deleteTab)
		buttonLayout.addWidget(deleteTabButton)
		
		layout.addLayout(buttonLayout)
		
		groupBox.setLayout(layout)
		return groupBox
	#--------------------------------------------------
	# createTabPanel ]/*}}}*/

	# loadGroups [/*{{{*/
	#--------------------------------------------------
	def loadGroups(self):
		"""Load groups into list widget."""
		self.groupListWidget.clear()
		
		groups					= self.configManager.getGroups()
		for groupId, groupData in groups.items():
			item				= self.groupListWidget.addItem(groupData["name"])
			self.groupListWidget.item(self.groupListWidget.count() - 1).setData(Qt.UserRole, groupId)
		
		if self.groupListWidget.count() > 0:
			self.groupListWidget.setCurrentRow(0)
	#--------------------------------------------------
	# loadGroups ]/*}}}*/

	# onGroupSelectionChanged [/*{{{*/
	#--------------------------------------------------
	def onGroupSelectionChanged(self):
		"""Handle group selection change."""
		selectedItems			= self.groupListWidget.selectedItems()
		if not selectedItems:
			self.currentGroupId	= None
			self.tabListWidget.clear()
			return
		
		self.currentGroupId		= selectedItems[0].data(Qt.UserRole)
		self.loadTabs()
	#--------------------------------------------------
	# onGroupSelectionChanged ]/*}}}*/

	# loadTabs [/*{{{*/
	#--------------------------------------------------
	def loadTabs(self):
		"""Load tabs for current group."""
		self.tabListWidget.clear()
		
		if not self.currentGroupId:
			return
		
		groups					= self.configManager.getGroups()
		if self.currentGroupId not in groups:
			return
		
		tabs					= groups[self.currentGroupId]["tabs"]
		for tab in tabs:
			self.tabListWidget.addItem(f"{tab['title']} - {tab['url']}")
	#--------------------------------------------------
	# loadTabs ]/*}}}*/

	# addGroup [/*{{{*/
	#--------------------------------------------------
	def addGroup(self):
		"""Add a new group."""
		text, ok				= QInputDialog.getText(self, "Add Group", "Group name:")
		
		if ok and text:
			self.configManager.addGroup(text)
			self.loadGroups()
	#--------------------------------------------------
	# addGroup ]/*}}}*/

	# renameGroup [/*{{{*/
	#--------------------------------------------------
	def renameGroup(self):
		"""Rename selected group."""
		if not self.currentGroupId:
			QMessageBox.warning(self, "Warning", "Please select a group first.")
			return
		
		groups					= self.configManager.getGroups()
		currentName				= groups[self.currentGroupId]["name"]
		
		text, ok				= QInputDialog.getText(self, "Rename Group", 
													   "New group name:", 
													   text=currentName)
		
		if ok and text:
			self.configManager.renameGroup(self.currentGroupId, text)
			self.loadGroups()
	#--------------------------------------------------
	# renameGroup ]/*}}}*/

	# deleteGroup [/*{{{*/
	#--------------------------------------------------
	def deleteGroup(self):
		"""Delete selected group."""
		if not self.currentGroupId:
			QMessageBox.warning(self, "Warning", "Please select a group first.")
			return
		
		reply					= QMessageBox.question(self, "Confirm Delete",
													   "Delete this group and all its tabs?",
													   QMessageBox.Yes | QMessageBox.No)
		
		if reply == QMessageBox.Yes:
			self.configManager.deleteGroup(self.currentGroupId)
			self.loadGroups()
	#--------------------------------------------------
	# deleteGroup ]/*}}}*/

	# addTab [/*{{{*/
	#--------------------------------------------------
	def addTab(self):
		"""Add a new tab to current group."""
		if not self.currentGroupId:
			QMessageBox.warning(self, "Warning", "Please select a group first.")
			return
		
		dialog					= TabEditDialog(self)
		if dialog.exec_():
			title, url, refresh	= dialog.getValues()
			self.configManager.addTabToGroup(self.currentGroupId, title, url, refresh)
			self.loadTabs()
	#--------------------------------------------------
	# addTab ]/*}}}*/

	# editTab [/*{{{*/
	#--------------------------------------------------
	def editTab(self):
		"""Edit selected tab."""
		if not self.currentGroupId:
			QMessageBox.warning(self, "Warning", "Please select a group first.")
			return
		
		currentRow				= self.tabListWidget.currentRow()
		if currentRow < 0:
			QMessageBox.warning(self, "Warning", "Please select a tab first.")
			return
		
		groups					= self.configManager.getGroups()
		tab						= groups[self.currentGroupId]["tabs"][currentRow]
		
		dialog					= TabEditDialog(self, tab["title"], tab["url"], tab["refresh"])
		if dialog.exec_():
			title, url, refresh	= dialog.getValues()
			
			# Update tab
			self.configManager.removeTabFromGroup(self.currentGroupId, currentRow)
			self.configManager.groups[self.currentGroupId]["tabs"].insert(currentRow, {
				"title": title,
				"url": url,
				"refresh": refresh
			})
			self.configManager.saveConfig()
			self.loadTabs()
	#--------------------------------------------------
	# editTab ]/*}}}*/

	# deleteTab [/*{{{*/
	#--------------------------------------------------
	def deleteTab(self):
		"""Delete selected tab."""
		if not self.currentGroupId:
			QMessageBox.warning(self, "Warning", "Please select a group first.")
			return
		
		currentRow				= self.tabListWidget.currentRow()
		if currentRow < 0:
			QMessageBox.warning(self, "Warning", "Please select a tab first.")
			return
		
		reply					= QMessageBox.question(self, "Confirm Delete",
													   "Delete this tab?",
													   QMessageBox.Yes | QMessageBox.No)
		
		if reply == QMessageBox.Yes:
			self.configManager.removeTabFromGroup(self.currentGroupId, currentRow)
			self.loadTabs()
	#--------------------------------------------------
	# deleteTab ]/*}}}*/

	# accept [/*{{{*/
	#--------------------------------------------------
	def accept(self):
		"""Save geometry before accepting."""
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		settings.setValue("GroupManagerDialog/geometry", self.saveGeometry())
		super().accept()
	#--------------------------------------------------
	# accept ]/*}}}*/

	# reject [/*{{{*/
	#--------------------------------------------------
	def reject(self):
		"""Save geometry before rejecting."""
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		settings.setValue("GroupManagerDialog/geometry", self.saveGeometry())
		super().reject()
	#--------------------------------------------------
	# reject ]/*}}}*/

#--------------------------------------------------
# GroupManagerDialog ]/*}}}*/


# TabEditDialog [/*{{{*/
#--------------------------------------------------
class TabEditDialog(QDialog):
	"""Dialog for editing tab properties."""

	def __init__(self, parent=None, title="", url="", refresh=0):
		"""
		Initialize TabEditDialog.
		
		Args:
			parent: Parent widget
			title: Initial title
			url: Initial URL
			refresh: Initial refresh interval
		"""
		super().__init__(parent)
		
		self.baseUrl			= ""
		self.parameters			= []
		
		self.initUI(title, url, refresh)

	# parseUrl [/*{{{*/
	#--------------------------------------------------
	def parseUrl(self, url):
		"""
		Parse URL into base URL and parameters.
		
		Args:
			url: Full URL string
		"""
		parts					= url.split('?', 1)
		self.baseUrl			= parts[0] if parts else ""
		self.parameters			= []
		
		if len(parts) > 1:
			paramString			= parts[1]
			for param in paramString.split('&'):
				if '=' in param:
					key, value	= param.split('=', 1)
					self.parameters.append([key, value])
	#--------------------------------------------------
	# parseUrl ]/*}}}*/

	# buildUrl [/*{{{*/
	#--------------------------------------------------
	def buildUrl(self):
		"""
		Build URL from base URL and parameters.
		
		Returns:
			Complete URL string
		"""
		if not self.parameters:
			return self.baseUrl
		
		paramStrings			= []
		for key, value in self.parameters:
			paramStrings.append(f"{key}={value}")
		
		return self.baseUrl + "?" + "&".join(paramStrings)
	#--------------------------------------------------
	# buildUrl ]/*}}}*/

	# initUI [/*{{{*/
	#--------------------------------------------------
	def initUI(self, title, url, refresh):
		"""Initialize user interface."""
		self.setWindowTitle("Tab Properties")
		
		# Load saved geometry or use default
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		geometry				= settings.value("TabEditDialog/geometry")
		if geometry:
			self.restoreGeometry(geometry)
		else:
			self.resize(600, 400)
		
		layout					= QVBoxLayout()
		
		# Title
		formLayout				= QFormLayout()
		self.titleEdit			= QLineEdit(title)
		formLayout.addRow("Title:", self.titleEdit)
		
		# Base URL
		self.parseUrl(url)
		self.baseUrlEdit		= QLineEdit(self.baseUrl)
		formLayout.addRow("Base URL:", self.baseUrlEdit)
		
		# Refresh interval
		self.refreshSpinBox		= QSpinBox()
		self.refreshSpinBox.setMinimum(0)
		self.refreshSpinBox.setMaximum(3600)
		self.refreshSpinBox.setSuffix(" seconds")
		self.refreshSpinBox.setSpecialValueText("Disabled")
		self.refreshSpinBox.setValue(refresh)
		formLayout.addRow("Auto-Refresh:", self.refreshSpinBox)
		
		layout.addLayout(formLayout)
		
		# URL Parameters section
		paramLabel				= QLabel("URL Parameters:")
		paramLabel.setStyleSheet("font-weight: bold;")
		layout.addWidget(paramLabel)
		
		# Parameters table
		self.paramTable			= QTableWidget()
		self.paramTable.setColumnCount(2)
		self.paramTable.setHorizontalHeaderLabels(["Parameter", "Value"])
		
		# Set size policy to allow shrinking
		from PyQt5.QtWidgets import QSizePolicy
		self.paramTable.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
		
		# Configure column behavior
		self.paramTable.horizontalHeader().setSectionResizeMode(0, QHeaderView.Interactive)
		self.paramTable.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
		self.paramTable.setColumnWidth(0, 200)
		
		# Enable word wrap for long values
		self.paramTable.setWordWrap(True)
		
		# Fill table with existing parameters
		self.paramTable.setRowCount(len(self.parameters))
		for row, (key, value) in enumerate(self.parameters):
			self.paramTable.setItem(row, 0, QTableWidgetItem(key))
			self.paramTable.setItem(row, 1, QTableWidgetItem(value))
		
		layout.addWidget(self.paramTable)
		
		# Parameter buttons
		paramButtonLayout		= QHBoxLayout()
		
		addParamButton			= QPushButton("Add Row")
		addParamButton.clicked.connect(self.addParameterRow)
		paramButtonLayout.addWidget(addParamButton)
		
		deleteParamButton		= QPushButton("Delete Row")
		deleteParamButton.clicked.connect(self.deleteParameterRow)
		paramButtonLayout.addWidget(deleteParamButton)
		
		paramButtonLayout.addStretch()
		layout.addLayout(paramButtonLayout)
		
		# Buttons
		buttonLayout			= QHBoxLayout()
		
		okButton				= QPushButton("OK")
		okButton.clicked.connect(self.accept)
		buttonLayout.addWidget(okButton)
		
		cancelButton			= QPushButton("Cancel")
		cancelButton.clicked.connect(self.reject)
		buttonLayout.addWidget(cancelButton)
		
		layout.addLayout(buttonLayout)
		
		self.setLayout(layout)
	#--------------------------------------------------
	# initUI ]/*}}}*/

	# addParameterRow [/*{{{*/
	#--------------------------------------------------
	def addParameterRow(self):
		"""Add a new parameter row to table."""
		rowCount				= self.paramTable.rowCount()
		self.paramTable.insertRow(rowCount)
		self.paramTable.setItem(rowCount, 0, QTableWidgetItem(""))
		self.paramTable.setItem(rowCount, 1, QTableWidgetItem(""))
	#--------------------------------------------------
	# addParameterRow ]/*}}}*/

	# deleteParameterRow [/*{{{*/
	#--------------------------------------------------
	def deleteParameterRow(self):
		"""Delete selected parameter row from table."""
		currentRow				= self.paramTable.currentRow()
		if currentRow >= 0:
			self.paramTable.removeRow(currentRow)
	#--------------------------------------------------
	# deleteParameterRow ]/*}}}*/

	# getValues [/*{{{*/
	#--------------------------------------------------
	def getValues(self):
		"""Return entered values."""
		# Get base URL
		baseUrl					= self.baseUrlEdit.text()
		
		# Get parameters from table
		self.parameters			= []
		for row in range(self.paramTable.rowCount()):
			keyItem				= self.paramTable.item(row, 0)
			valueItem			= self.paramTable.item(row, 1)
			
			if keyItem and valueItem:
				key				= keyItem.text().strip()
				value			= valueItem.text().strip()
				if key:  # Only add if key is not empty
					self.parameters.append([key, value])
		
		# Update base URL
		self.baseUrl			= baseUrl
		
		# Build complete URL
		url						= self.buildUrl()
		
		return (self.titleEdit.text(),
				url,
				self.refreshSpinBox.value())
	#--------------------------------------------------
	# getValues ]/*}}}*/

	# accept [/*{{{*/
	#--------------------------------------------------
	def accept(self):
		"""Save geometry before accepting."""
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		settings.setValue("TabEditDialog/geometry", self.saveGeometry())
		super().accept()
	#--------------------------------------------------
	# accept ]/*}}}*/

	# reject [/*{{{*/
	#--------------------------------------------------
	def reject(self):
		"""Save geometry before rejecting."""
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		settings.setValue("TabEditDialog/geometry", self.saveGeometry())
		super().reject()
	#--------------------------------------------------
	# reject ]/*}}}*/

#--------------------------------------------------
# TabEditDialog ]/*}}}*/


# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW