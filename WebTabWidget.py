#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Wed Oct  1 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Wed Oct  1 00:00:00 CEST 2025	on ubuntu-HP
#	$Id: WebTabWidget.py,v 1.3 2025/10/05 09:00:00 markus Exp $

"""
WebTabWidget - Custom widget for displaying web content with auto-refresh.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.3 $"
__date__						= "$Date: 2025/10/05 09:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QTimer, QUrl
from PyQt5.QtGui import QPixmap, QPainter
#--------------------------------------------------
# Imports ]/*}}}*/


# WebTabWidget [/*{{{*/
#--------------------------------------------------
class WebTabWidget(QWidget):
	"""Widget containing a web view with auto-refresh capability."""

	def __init__(self, title, url, refreshInterval=0, parent=None):
		"""
		Initialize WebTabWidget.

		Args:
			title: Tab title
			url: URL to load
			refreshInterval: Auto-refresh interval in seconds (0 = disabled)
			parent: Parent widget
		"""
		super().__init__(parent)

		self.title				= title
		self.url				= url
		self.refreshInterval	= refreshInterval
		self.thumbnailCallback	= None  # Callback for auto-generated thumbnails

		self.initUI()
		self.loadUrl()

		if self.refreshInterval > 0:
			self.startAutoRefresh()

	# initUI [/*{{{*/
	#--------------------------------------------------
	def initUI(self):
		"""Initialize user interface."""
		layout					= QVBoxLayout()
		layout.setContentsMargins(0, 0, 0, 0)
		
		# URL bar
		self.urlBar				= QLineEdit()
		self.urlBar.setReadOnly(True)
		self.urlBar.setText(self.url)
		layout.addWidget(self.urlBar)
		
		# Web view
		self.webView			= QWebEngineView()
		layout.addWidget(self.webView)
		
		self.setLayout(layout)
		
		# Connect load signals for debug output
		self.webView.loadStarted.connect(self.onLoadStarted)
		self.webView.loadProgress.connect(self.onLoadProgress)
		self.webView.loadFinished.connect(self.onLoadFinished)
		
		# Timer for auto-refresh
		self.refreshTimer		= QTimer()
		self.refreshTimer.timeout.connect(self.refresh)
	#--------------------------------------------------
	# initUI ]/*}}}*/

	# loadUrl [/*{{{*/
	#--------------------------------------------------
	def loadUrl(self):
		"""Load the configured URL."""
		self.webView.load(QUrl(self.url))
	#--------------------------------------------------
	# loadUrl ]/*}}}*/

	# refresh [/*{{{*/
	#--------------------------------------------------
	def refresh(self):
		"""Reload the current page."""
		self.webView.reload()
	#--------------------------------------------------
	# refresh ]/*}}}*/

	# setRefreshInterval [/*{{{*/
	#--------------------------------------------------
	def setRefreshInterval(self, seconds):
		"""
		Set auto-refresh interval.
		
		Args:
			seconds: Refresh interval in seconds (0 = disabled)
		"""
		self.refreshInterval	= seconds
		
		if seconds > 0:
			self.startAutoRefresh()
		else:
			self.stopAutoRefresh()
	#--------------------------------------------------
	# setRefreshInterval ]/*}}}*/

	# startAutoRefresh [/*{{{*/
	#--------------------------------------------------
	def startAutoRefresh(self):
		"""Start auto-refresh timer."""
		if self.refreshInterval > 0:
			self.refreshTimer.start(self.refreshInterval * 1000)
	#--------------------------------------------------
	# startAutoRefresh ]/*}}}*/

	# stopAutoRefresh [/*{{{*/
	#--------------------------------------------------
	def stopAutoRefresh(self):
		"""Stop auto-refresh timer."""
		self.refreshTimer.stop()
	#--------------------------------------------------
	# stopAutoRefresh ]/*}}}*/

	# setThumbnailCallback [/*{{{*/
	#--------------------------------------------------
	def setThumbnailCallback(self, callback):
		"""
		Set callback for auto-generated thumbnails.

		Args:
			callback: Function to call with (url, pixmap) when thumbnail is ready
		"""
		self.thumbnailCallback	= callback
	#--------------------------------------------------
	# setThumbnailCallback ]/*}}}*/

	# captureScreenshot [/*{{{*/
	#--------------------------------------------------
	def captureScreenshot(self, callback):
		"""
		Capture screenshot of web view.

		Args:
			callback: Function to call with QPixmap result
		"""
		# Force widget update before capturing
		self.webView.update()
		self.update()

		# Process all pending events to ensure rendering is complete
		QApplication.processEvents()

		def doCapture():
			# Process events again before grabbing
			QApplication.processEvents()

			# Grab the entire widget (includes web content)
			pixmap				= self.grab()

			# Get URL bar height from actual widget
			urlBarHeight		= self.urlBar.height()

			# Crop to remove URL bar
			if not pixmap.isNull() and pixmap.height() > urlBarHeight:
				# Crop the top part (URL bar)
				cropped			= pixmap.copy(0, urlBarHeight, pixmap.width(), pixmap.height() - urlBarHeight)
				print(f"Captured screenshot: {cropped.width()}x{cropped.height()}")
				callback(cropped)
			else:
				print(f"Captured screenshot (no crop): {pixmap.width()}x{pixmap.height()}")
				callback(pixmap)

		# Small delay to ensure rendering is complete
		QTimer.singleShot(100, doCapture)
	#--------------------------------------------------
	# captureScreenshot ]/*}}}*/

	# onLoadStarted [/*{{{*/
	#--------------------------------------------------
	def onLoadStarted(self):
		"""Handle load started event."""
		print(f"[{self.title}] Loading started: {self.url}")
	#--------------------------------------------------
	# onLoadStarted ]/*}}}*/

	# onLoadProgress [/*{{{*/
	#--------------------------------------------------
	def onLoadProgress(self, progress):
		"""Handle load progress event."""
		if progress % 25 == 0:  # Print every 25%
			print(f"[{self.title}] Loading progress: {progress}%")
	#--------------------------------------------------
	# onLoadProgress ]/*}}}*/

	# onLoadFinished [/*{{{*/
	#--------------------------------------------------
	def onLoadFinished(self, success):
		"""Handle load finished event."""
		if success:
			print(f"[{self.title}] Loading finished successfully")
			# Trigger a reload to ensure all dynamic content is loaded
			if not hasattr(self, '_reloaded'):
				print(f"[{self.title}] AUTO-RELOAD triggered in 1000ms")
				self._reloaded = True
				QTimer.singleShot(1000, self.doAutoReload)
			else:
				print(f"[{self.title}] Already reloaded, skipping auto-reload")
				# After reload is complete, generate thumbnail if visible
				if self.isVisible() and self.thumbnailCallback:
					print(f"[{self.title}] Generating thumbnail in 2000ms")
					QTimer.singleShot(2000, self.generateThumbnail)
		else:
			print(f"[{self.title}] Loading FAILED!")
			print(f"[{self.title}] URL: {self.url}")
	#--------------------------------------------------
	# onLoadFinished ]/*}}}*/

	# doAutoReload [/*{{{*/
	#--------------------------------------------------
	def doAutoReload(self):
		"""Perform automatic reload."""
		print(f"[{self.title}] Executing AUTO-RELOAD now")
		self.webView.reload()
	#--------------------------------------------------
	# doAutoReload ]/*}}}*/

	# generateThumbnail [/*{{{*/
	#--------------------------------------------------
	def generateThumbnail(self):
		"""Generate thumbnail automatically after page load."""
		print(f"[{self.title}] Generating thumbnail now")

		def callback(pixmap):
			if self.thumbnailCallback and not pixmap.isNull():
				print(f"[{self.title}] Thumbnail generated: {pixmap.width()}x{pixmap.height()}")
				self.thumbnailCallback(self.url, pixmap)
			else:
				print(f"[{self.title}] Thumbnail generation failed or no callback set")

		self.captureScreenshot(callback)
	#--------------------------------------------------
	# generateThumbnail ]/*}}}*/

#--------------------------------------------------
# WebTabWidget ]/*}}}*/


# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW