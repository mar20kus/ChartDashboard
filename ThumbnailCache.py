#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Thu Oct  2 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Thu Oct  2 00:00:00 CEST 2025	on ubuntu-HP
#	$Id: ThumbnailCache.py,v 1.1 2025/10/02 18:00:00 markus Exp $

"""
ThumbnailCache - Manages persistent thumbnail storage for web tabs.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.1 $"
__date__						= "$Date: 2025/10/02 18:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
import os
import hashlib
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import QStandardPaths
#--------------------------------------------------
# Imports ]/*}}}*/


# ThumbnailCache [/*{{{*/
#--------------------------------------------------
class ThumbnailCache:
	"""Manages thumbnail caching to disk."""

	def __init__(self):
		"""Initialize ThumbnailCache."""
		# Get cache directory
		cacheLocation			= QStandardPaths.writableLocation(QStandardPaths.CacheLocation)
		self.cacheDir			= os.path.join(cacheLocation, "ChartDashboard", "thumbnails")
		
		# Create cache directory if it doesn't exist
		os.makedirs(self.cacheDir, exist_ok=True)
		
		print(f"Thumbnail cache directory: {self.cacheDir}")

	# getUrlHash [/*{{{*/
	#--------------------------------------------------
	def getUrlHash(self, url):
		"""
		Generate hash from URL for filename.
		
		Args:
			url: URL string
			
		Returns:
			Hash string
		"""
		return hashlib.md5(url.encode()).hexdigest()
	#--------------------------------------------------
	# getUrlHash ]/*}}}*/

	# getCachePath [/*{{{*/
	#--------------------------------------------------
	def getCachePath(self, url):
		"""
		Get cache file path for URL.
		
		Args:
			url: URL string
			
		Returns:
			Full path to cache file
		"""
		urlHash					= self.getUrlHash(url)
		return os.path.join(self.cacheDir, f"{urlHash}.png")
	#--------------------------------------------------
	# getCachePath ]/*}}}*/

	# saveThumbnail [/*{{{*/
	#--------------------------------------------------
	def saveThumbnail(self, url, pixmap):
		"""
		Save thumbnail to cache.
		
		Args:
			url: URL string
			pixmap: QPixmap to save
			
		Returns:
			True if successful
		"""
		try:
			cachePath			= self.getCachePath(url)
			# Save with maximum quality (100) for best results
			success				= pixmap.save(cachePath, "PNG", 100)
			
			if success:
				print(f"Saved thumbnail for: {url}")
			else:
				print(f"Failed to save thumbnail for: {url}")
			
			return success
		except Exception as e:
			print(f"Error saving thumbnail: {e}")
			return False
	#--------------------------------------------------
	# saveThumbnail ]/*}}}*/

	# loadThumbnail [/*{{{*/
	#--------------------------------------------------
	def loadThumbnail(self, url):
		"""
		Load thumbnail from cache.
		
		Args:
			url: URL string
			
		Returns:
			QPixmap or None if not found
		"""
		try:
			cachePath			= self.getCachePath(url)
			
			if os.path.exists(cachePath):
				pixmap			= QPixmap(cachePath)
				if not pixmap.isNull():
					print(f"Loaded thumbnail from cache: {url}")
					return pixmap
			
			return None
		except Exception as e:
			print(f"Error loading thumbnail: {e}")
			return None
	#--------------------------------------------------
	# loadThumbnail ]/*}}}*/

	# hasThumbnail [/*{{{*/
	#--------------------------------------------------
	def hasThumbnail(self, url):
		"""
		Check if thumbnail exists in cache.
		
		Args:
			url: URL string
			
		Returns:
			True if thumbnail exists
		"""
		cachePath				= self.getCachePath(url)
		return os.path.exists(cachePath)
	#--------------------------------------------------
	# hasThumbnail ]/*}}}*/

	# clearCache [/*{{{*/
	#--------------------------------------------------
	def clearCache(self):
		"""Clear all thumbnails from cache."""
		try:
			for filename in os.listdir(self.cacheDir):
				if filename.endswith(".png"):
					filepath	= os.path.join(self.cacheDir, filename)
					os.remove(filepath)
			
			print("Thumbnail cache cleared")
			return True
		except Exception as e:
			print(f"Error clearing cache: {e}")
			return False
	#--------------------------------------------------
	# clearCache ]/*}}}*/

#--------------------------------------------------
# ThumbnailCache ]/*}}}*/


# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW