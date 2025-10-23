#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Wed Oct  1 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Wed Oct  1 00:00:00 CEST 2025	on ubuntu-HP
#	$Id: MainWindow.py,v 1.3 2025/10/04 14:00:00 markus Exp $

"""
MainWindow - Main application window managing tab groups and views.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.3 $"
__date__						= "$Date: 2025/10/04 14:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
							 QPushButton, QStackedWidget, QComboBox, QSpinBox,
							 QLabel, QToolBar, QAction, QMessageBox)
from PyQt5.QtCore import Qt, QTimer, QSettings
from PyQt5.QtGui import QIcon, QKeySequence
from ConfigManager import ConfigManager
from CardView import CardView
from WebTabWidget import WebTabWidget
from GroupManagerDialog import GroupManagerDialog
from ThumbnailCache import ThumbnailCache
#--------------------------------------------------
# Imports ]/*}}}*/


# MainWindow [/*{{{*/
#--------------------------------------------------
class MainWindow(QMainWindow):
	"""Main application window."""

	def __init__(self):
		"""Initialize MainWindow."""
		super().__init__()
		
		self.configManager		= ConfigManager()
		self.thumbnailCache		= ThumbnailCache()
		self.currentGroupId		= None
		self.currentTabIndex	= -1
		self.webTabs			= []
		
		self.initUI()
		self.loadGroups()

	# initUI [/*{{{*/
	#--------------------------------------------------
	def initUI(self):
		"""Initialize user interface."""
		self.setWindowTitle("ChartDashboard")
		
		# Load saved geometry or use default
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		geometry				= settings.value("MainWindow/geometry")
		if geometry:
			self.restoreGeometry(geometry)
		else:
			self.setGeometry(100, 100, 1200, 800)
		
		# Central widget with stacked layout
		centralWidget			= QWidget()
		self.setCentralWidget(centralWidget)
		
		mainLayout				= QVBoxLayout()
		centralWidget.setLayout(mainLayout)
		
		# Toolbar
		self.createToolbar()
		
		# Control panel
		controlPanel			= self.createControlPanel()
		mainLayout.addWidget(controlPanel)
		
		# Stacked widget for switching between card view and full view
		self.stackedWidget		= QStackedWidget()
		mainLayout.addWidget(self.stackedWidget)
		
		# Card view
		self.cardView			= CardView()
		self.cardView.cardDoubleClicked.connect(self.showFullView)
		self.stackedWidget.addWidget(self.cardView)
		
		# Full view container
		self.fullViewWidget		= QWidget()
		fullViewLayout			= QVBoxLayout()
		self.fullViewWidget.setLayout(fullViewLayout)
		
		# Back button for full view
		backButton				= QPushButton("← Back to Cards")
		backButton.clicked.connect(self.showCardView)
		fullViewLayout.addWidget(backButton)
		
		# Web tab will be added here
		self.fullViewContainer	= QVBoxLayout()
		fullViewLayout.addLayout(self.fullViewContainer)

		self.stackedWidget.addWidget(self.fullViewWidget)

		# Hidden container for web tabs to ensure they render properly
		# This allows thumbnails to be captured correctly
		self.hiddenWebContainer = QWidget()
		self.hiddenWebLayout = QVBoxLayout()
		self.hiddenWebContainer.setLayout(self.hiddenWebLayout)
		self.hiddenWebContainer.setVisible(False)  # Hidden but allows rendering
		
		# Start with card view
		self.stackedWidget.setCurrentIndex(0)
		
		# ESC key shortcut to return to card view
		self.escAction			= QAction(self)
		self.escAction.setShortcut(QKeySequence(Qt.Key_Escape))
		self.escAction.triggered.connect(self.showCardView)
		self.addAction(self.escAction)
	#--------------------------------------------------
	# initUI ]/*}}}*/

	# createToolbar [/*{{{*/
	#--------------------------------------------------
	def createToolbar(self):
		"""Create application toolbar."""
		toolbar					= QToolBar()
		self.addToolBar(toolbar)
		
		# Manage groups action
		manageGroupsAction		= QAction("Manage Groups", self)
		manageGroupsAction.triggered.connect(self.openGroupManager)
		toolbar.addAction(manageGroupsAction)
		
		# Refresh all action
		refreshAction			= QAction("Refresh All", self)
		refreshAction.triggered.connect(self.refreshAllTabs)
		toolbar.addAction(refreshAction)
	#--------------------------------------------------
	# createToolbar ]/*}}}*/

	# createControlPanel [/*{{{*/
	#--------------------------------------------------
	def createControlPanel(self):
		"""Create control panel for group selection and grid settings."""
		panel					= QWidget()
		layout					= QHBoxLayout()
		panel.setLayout(layout)
		
		# Group selector
		layout.addWidget(QLabel("Tab Group:"))
		self.groupComboBox		= QComboBox()
		self.groupComboBox.currentIndexChanged.connect(self.onGroupChanged)
		layout.addWidget(self.groupComboBox)
		
		layout.addSpacing(20)
		
		# Grid size controls
		layout.addWidget(QLabel("Rows:"))
		self.rowsSpinBox		= QSpinBox()
		self.rowsSpinBox.setMinimum(1)
		self.rowsSpinBox.setMaximum(10)
		self.rowsSpinBox.setValue(2)
		self.rowsSpinBox.valueChanged.connect(self.onGridSizeChanged)
		layout.addWidget(self.rowsSpinBox)
		
		layout.addWidget(QLabel("Columns:"))
		self.colsSpinBox		= QSpinBox()
		self.colsSpinBox.setMinimum(1)
		self.colsSpinBox.setMaximum(10)
		self.colsSpinBox.setValue(2)
		self.colsSpinBox.valueChanged.connect(self.onGridSizeChanged)
		layout.addWidget(self.colsSpinBox)
		
		layout.addStretch()
		
		return panel
	#--------------------------------------------------
	# createControlPanel ]/*}}}*/

	# loadGroups [/*{{{*/
	#--------------------------------------------------
	def loadGroups(self):
		"""Load groups from config and populate combo box."""
		self.groupComboBox.clear()
		
		groups					= self.configManager.getGroups()
		for groupId, groupData in groups.items():
			self.groupComboBox.addItem(groupData["name"], groupId)
		
		if self.groupComboBox.count() > 0:
			self.groupComboBox.setCurrentIndex(0)
	#--------------------------------------------------
	# loadGroups ]/*}}}*/

	# onGroupChanged [/*{{{*/
	#--------------------------------------------------
	def onGroupChanged(self, index):
		"""Handle group selection change."""
		if index < 0:
			return
		
		groupId					= self.groupComboBox.itemData(index)
		self.loadGroup(groupId)
	#--------------------------------------------------
	# onGroupChanged ]/*}}}*/

	# loadGroup [/*{{{*/
	#--------------------------------------------------
	def loadGroup(self, groupId):
		"""Load and display a specific group."""
		self.currentGroupId		= groupId
		self.currentTabIndex	= -1
		groups					= self.configManager.getGroups()
		
		if groupId not in groups:
			return
		
		groupData				= groups[groupId]
		
		# Update grid size controls
		self.rowsSpinBox.blockSignals(True)
		self.colsSpinBox.blockSignals(True)
		self.rowsSpinBox.setValue(groupData["rows"])
		self.colsSpinBox.setValue(groupData["cols"])
		self.rowsSpinBox.blockSignals(False)
		self.colsSpinBox.blockSignals(False)
		
		# Clear existing cards and web tabs
		self.cardView.clearCards()
		self.clearWebTabs()
		
		# Set grid size
		self.cardView.setGridSize(groupData["rows"], groupData["cols"])
		
		# Create web tabs and cards
		for tabConfig in groupData["tabs"]:
			print(f"Creating tab: {tabConfig['title']}")
			print(f"  URL: {tabConfig['url']}")

			webTab				= WebTabWidget(
				tabConfig["title"],
				tabConfig["url"],
				tabConfig["refresh"]
			)
			self.webTabs.append(webTab)

			# Connect thumbnail signal to handler
			webTab.thumbnailCaptured.connect(self.onThumbnailCaptured)

			# Add web tab to hidden container so it can render properly
			# This ensures thumbnails can be captured correctly
			self.hiddenWebLayout.addWidget(webTab)

			# Try to load thumbnail from cache
			cachedThumbnail		= self.thumbnailCache.loadThumbnail(tabConfig["url"])
			if cachedThumbnail:
				print(f"  Loaded cached thumbnail for: {tabConfig['title']}")
			else:
				print(f"  No cached thumbnail for: {tabConfig['title']}")

			# Add card with cached thumbnail or placeholder
			self.cardView.addCard(tabConfig["title"], cachedThumbnail)
		
		# Show card view
		self.showCardView()
	#--------------------------------------------------
	# loadGroup ]/*}}}*/

	# clearWebTabs [/*{{{*/
	#--------------------------------------------------
	def clearWebTabs(self):
		"""Clear all web tabs."""
		# Remove from hidden container
		for i in reversed(range(self.hiddenWebLayout.count())):
			widget				= self.hiddenWebLayout.itemAt(i).widget()
			if widget:
				self.hiddenWebLayout.removeWidget(widget)

		for webTab in self.webTabs:
			webTab.deleteLater()
		self.webTabs			= []
	#--------------------------------------------------
	# clearWebTabs ]/*}}}*/

	# onGridSizeChanged [/*{{{*/
	#--------------------------------------------------
	def onGridSizeChanged(self):
		"""Handle grid size change."""
		rows					= self.rowsSpinBox.value()
		cols					= self.colsSpinBox.value()
		
		self.cardView.setGridSize(rows, cols)
		
		if self.currentGroupId:
			self.configManager.updateGroupGrid(self.currentGroupId, rows, cols)
	#--------------------------------------------------
	# onGridSizeChanged ]/*}}}*/

	# showCardView [/*{{{*/
	#--------------------------------------------------
	def showCardView(self):
		"""Show card view."""
		print(f"showCardView() called, currentTabIndex: {self.currentTabIndex}")
		
		# Save tab index before resetting
		tabIndexToCapture		= self.currentTabIndex
		
		# Capture thumbnail from current tab BEFORE switching/removing
		if tabIndexToCapture >= 0 and tabIndexToCapture < len(self.webTabs):
			webTab				= self.webTabs[tabIndexToCapture]
			print(f"Capturing thumbnail for tab {tabIndexToCapture}")
			print(f"  Title: {webTab.title}")
			print(f"  URL: {webTab.url}")
			
			def callback(pixmap):
				print(f"Screenshot callback for: {webTab.title}")
				print(f"  Pixmap size: {pixmap.width()}x{pixmap.height()}")
				if not pixmap.isNull():
					# Save to cache
					success		= self.thumbnailCache.saveThumbnail(webTab.url, pixmap)
					print(f"  Save to cache: {success}")
					
					# Update card thumbnail
					if tabIndexToCapture < len(self.cardView.cards):
						print(f"  Updating card {tabIndexToCapture}: {self.cardView.cards[tabIndexToCapture].title}")
						self.cardView.cards[tabIndexToCapture].setThumbnail(pixmap)
						print("  Card thumbnail updated")
				else:
					print("ERROR: Pixmap is null!")
			
			webTab.captureScreenshot(callback)
		
		# Small delay to ensure screenshot is captured before removing widget
		QTimer.singleShot(200, self.finishShowCardView)
	#--------------------------------------------------
	# showCardView ]/*}}}*/

	# finishShowCardView [/*{{{*/
	#--------------------------------------------------
	def finishShowCardView(self):
		"""Finish switching to card view after screenshot is captured."""
		# Move web tab back to hidden container before switching view
		for i in reversed(range(self.fullViewContainer.count())):
			widget				= self.fullViewContainer.itemAt(i).widget()
			if widget:
				self.fullViewContainer.removeWidget(widget)
				# Move back to hidden container instead of setting parent to None
				self.hiddenWebLayout.addWidget(widget)

		# Switch to card view
		self.stackedWidget.setCurrentIndex(0)

		# Reset current tab index
		self.currentTabIndex	= -1
	#--------------------------------------------------
	# finishShowCardView ]/*}}}*/

	# showFullView [/*{{{*/
	#--------------------------------------------------
	def showFullView(self, tabIndex):
		"""
		Show full view of a specific tab.

		Args:
			tabIndex: Index of tab to show
		"""
		if 0 <= tabIndex < len(self.webTabs):
			# Store current tab index
			self.currentTabIndex = tabIndex

			# Clear existing content in full view and detach properly
			for i in reversed(range(self.fullViewContainer.count())):
				widget			= self.fullViewContainer.itemAt(i).widget()
				if widget:
					self.fullViewContainer.removeWidget(widget)
					widget.setParent(None)

			# Get selected web tab and move it from hidden container to full view
			webTab				= self.webTabs[tabIndex]
			self.hiddenWebLayout.removeWidget(webTab)
			self.fullViewContainer.addWidget(webTab)

			# Switch to full view
			self.stackedWidget.setCurrentIndex(1)

			# Reload to ensure charts are rendered in visible context
			print(f"Full View: Triggering reload for {webTab.title}")
			QTimer.singleShot(500, webTab.refresh)
	#--------------------------------------------------
	# showFullView ]/*}}}*/

	# openGroupManager [/*{{{*/
	#--------------------------------------------------
	def openGroupManager(self):
		"""Open group manager dialog."""
		# Remember current group
		previousGroupId			= self.currentGroupId
		
		dialog					= GroupManagerDialog(self.configManager, self)
		if dialog.exec_():
			# Reload groups if changes were made
			self.loadGroups()
			
			# Restore previous group if it still exists
			if previousGroupId:
				for idx in range(self.groupComboBox.count()):
					if self.groupComboBox.itemData(idx) == previousGroupId:
						self.groupComboBox.setCurrentIndex(idx)
						break
	#--------------------------------------------------
	# openGroupManager ]/*}}}*/

	# refreshAllTabs [/*{{{*/
	#--------------------------------------------------
	def refreshAllTabs(self):
		"""Refresh all web tabs."""
		for webTab in self.webTabs:
			webTab.refresh()
	#--------------------------------------------------
	# refreshAllTabs ]/*}}}*/

	# onThumbnailCaptured [/*{{{*/
	#--------------------------------------------------
	def onThumbnailCaptured(self, url, pixmap):
		"""
		Handle thumbnail captured signal from WebTabWidget.

		Args:
			url: URL of the page
			pixmap: Captured thumbnail
		"""
		print(f"MainWindow: Received thumbnail for URL: {url}")
		print(f"  Pixmap size: {pixmap.width()}x{pixmap.height()}")

		# Save thumbnail to cache
		success = self.thumbnailCache.saveThumbnail(url, pixmap)
		print(f"Saved thumbnail for: {url}")
		print(f"  Saved to cache: {success}")

		# Find the corresponding card and update it
		for i, webTab in enumerate(self.webTabs):
			if webTab.url == url:
				if i < len(self.cardView.cards):
					print(f"  Updating card {i}: {self.cardView.cards[i].title}")
					self.cardView.cards[i].setThumbnail(pixmap)
					print("  Card thumbnail updated successfully")
				break
	#--------------------------------------------------
	# onThumbnailCaptured ]/*}}}*/

	# closeEvent [/*{{{*/
	#--------------------------------------------------
	def closeEvent(self, event):
		"""Save geometry before closing."""
		settings				= QSettings("ChartDashboard", "ChartDashboard")
		settings.setValue("MainWindow/geometry", self.saveGeometry())
		event.accept()
	#--------------------------------------------------
	# closeEvent ]/*}}}*/

#--------------------------------------------------
# MainWindow ]/*}}}*/


# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW