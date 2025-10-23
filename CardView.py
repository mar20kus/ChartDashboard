#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#	Created:	Wed Oct  1 00:00:00 CEST 2025	by M. Biermaier	on ubuntu-HP
#	Version:	Thu Oct  2 13:00:00 CEST 2025	on ubuntu-HP
#	$Id: CardView.py,v 1.2 2025/10/02 17:00:00 markus Exp $

"""
CardView - Grid view displaying tab cards with thumbnails.
"""

__author__						= "M. Biermaier"
__version__						= "$Revision: 1.2 $"
__date__						= "$Date: 2025/10/02 17:00:00 $"


# Imports [/*{{{*/
#--------------------------------------------------
from PyQt5.QtWidgets import (QWidget, QGridLayout, QLabel, QFrame,
							 QVBoxLayout, QScrollArea, QPushButton)
from PyQt5.QtCore import Qt, pyqtSignal, QSize
from PyQt5.QtGui import QPixmap, QPalette, QColor
#--------------------------------------------------
# Imports ]/*}}}*/


# TabCard [/*{{{*/
#--------------------------------------------------
class TabCard(QFrame):
	"""Single card representing a tab with thumbnail."""
	
	doubleClicked				= pyqtSignal(int)  # Emits tab index

	def __init__(self, tabIndex, title, thumbnail=None, parent=None):
		"""
		Initialize TabCard.
		
		Args:
			tabIndex: Index of this tab
			title: Tab title
			thumbnail: QPixmap thumbnail (None for placeholder)
			parent: Parent widget
		"""
		super().__init__(parent)
		
		self.tabIndex			= tabIndex
		self.title				= title
		
		self.initUI(thumbnail)

	# initUI [/*{{{*/
	#--------------------------------------------------
	def initUI(self, thumbnail):
		"""Initialize user interface."""
		self.setFrameStyle(QFrame.Box | QFrame.Raised)
		self.setLineWidth(2)
		self.setMinimumSize(320, 240)
		
		layout					= QVBoxLayout()
		layout.setSpacing(5)
		layout.setContentsMargins(5, 5, 5, 5)
		
		# Thumbnail or placeholder
		self.thumbnailLabel		= QLabel()
		self.thumbnailLabel.setAlignment(Qt.AlignCenter)
		self.thumbnailLabel.setScaledContents(False)  # Better quality
		self.thumbnailLabel.setMinimumSize(310, 200)
		
		if thumbnail:
			self.setThumbnail(thumbnail)
		else:
			self.setPlaceholder()
		
		layout.addWidget(self.thumbnailLabel, 1)  # Stretch factor 1
		
		# Title label
		titleLabel				= QLabel(self.title)
		titleLabel.setAlignment(Qt.AlignCenter)
		titleLabel.setWordWrap(False)
		titleLabel.setStyleSheet("font-weight: bold; font-size: 11pt;")
		titleLabel.setMaximumHeight(30)
		layout.addWidget(titleLabel, 0)  # Stretch factor 0
		
		self.setLayout(layout)
		
		# Enable mouse tracking for hover effect
		self.setMouseTracking(True)
	#--------------------------------------------------
	# initUI ]/*}}}*/

	# setThumbnail [/*{{{*/
	#--------------------------------------------------
	def setThumbnail(self, pixmap):
		"""Set thumbnail image with high quality scaling."""
		# Scale with high quality transformation using scaledToWidth
		scaled					= pixmap.scaledToWidth(310, Qt.SmoothTransformation)
		self.thumbnailLabel.setPixmap(scaled)
	#--------------------------------------------------
	# setThumbnail ]/*}}}*/

	# setPlaceholder [/*{{{*/
	#--------------------------------------------------
	def setPlaceholder(self):
		"""Set placeholder image."""
		placeholder				= QPixmap(310, 200)
		placeholder.fill(QColor(200, 200, 200))
		self.thumbnailLabel.setPixmap(placeholder)
	#--------------------------------------------------
	# setPlaceholder ]/*}}}*/

	# mouseDoubleClickEvent [/*{{{*/
	#--------------------------------------------------
	def mouseDoubleClickEvent(self, event):
		"""Handle double click event."""
		self.doubleClicked.emit(self.tabIndex)
	#--------------------------------------------------
	# mouseDoubleClickEvent ]/*}}}*/

	# enterEvent [/*{{{*/
	#--------------------------------------------------
	def enterEvent(self, event):
		"""Handle mouse enter event for hover effect."""
		self.setLineWidth(3)
		self.setStyleSheet("background-color: #e0e0e0;")
	#--------------------------------------------------
	# enterEvent ]/*}}}*/

	# leaveEvent [/*{{{*/
	#--------------------------------------------------
	def leaveEvent(self, event):
		"""Handle mouse leave event."""
		self.setLineWidth(2)
		self.setStyleSheet("")
	#--------------------------------------------------
	# leaveEvent ]/*}}}*/

#--------------------------------------------------
# TabCard ]/*}}}*/


# CardView [/*{{{*/
#--------------------------------------------------
class CardView(QWidget):
	"""Grid view displaying multiple tab cards."""
	
	cardDoubleClicked			= pyqtSignal(int)  # Emits tab index

	def __init__(self, rows=2, cols=2, parent=None):
		"""
		Initialize CardView.
		
		Args:
			rows: Number of rows in grid
			cols: Number of columns in grid
			parent: Parent widget
		"""
		super().__init__(parent)
		
		self.rows				= rows
		self.cols				= cols
		self.cards				= []
		
		self.initUI()

	# initUI [/*{{{*/
	#--------------------------------------------------
	def initUI(self):
		"""Initialize user interface."""
		mainLayout				= QVBoxLayout()
		
		# Scroll area for cards
		scrollArea				= QScrollArea()
		scrollArea.setWidgetResizable(True)
		
		self.cardContainer		= QWidget()
		self.gridLayout			= QGridLayout()
		self.gridLayout.setSpacing(10)
		self.cardContainer.setLayout(self.gridLayout)
		
		scrollArea.setWidget(self.cardContainer)
		mainLayout.addWidget(scrollArea)
		
		self.setLayout(mainLayout)
	#--------------------------------------------------
	# initUI ]/*}}}*/

	# setGridSize [/*{{{*/
	#--------------------------------------------------
	def setGridSize(self, rows, cols):
		"""
		Set grid size.
		
		Args:
			rows: Number of rows
			cols: Number of columns
		"""
		self.rows				= rows
		self.cols				= cols
		self.updateLayout()
	#--------------------------------------------------
	# setGridSize ]/*}}}*/

	# addCard [/*{{{*/
	#--------------------------------------------------
	def addCard(self, title, thumbnail=None):
		"""
		Add a card to the view.
		
		Args:
			title: Card title
			thumbnail: QPixmap thumbnail (None for placeholder)
		"""
		tabIndex				= len(self.cards)
		card					= TabCard(tabIndex, title, thumbnail)
		card.doubleClicked.connect(self.onCardDoubleClick)
		
		self.cards.append(card)
		self.updateLayout()
	#--------------------------------------------------
	# addCard ]/*}}}*/

	# clearCards [/*{{{*/
	#--------------------------------------------------
	def clearCards(self):
		"""Remove all cards."""
		for card in self.cards:
			self.gridLayout.removeWidget(card)
			card.deleteLater()
		
		self.cards				= []
	#--------------------------------------------------
	# clearCards ]/*}}}*/

	# updateLayout [/*{{{*/
	#--------------------------------------------------
	def updateLayout(self):
		"""Update card layout based on grid size."""
		# Remove all cards from layout
		for i in reversed(range(self.gridLayout.count())):
			self.gridLayout.itemAt(i).widget().setParent(None)
		
		# Re-add cards in grid
		for idx, card in enumerate(self.cards):
			row					= idx // self.cols
			col					= idx % self.cols
			self.gridLayout.addWidget(card, row, col)
	#--------------------------------------------------
	# updateLayout ]/*}}}*/

	# updateThumbnails [/*{{{*/
	#--------------------------------------------------
	def updateThumbnails(self, thumbnails):
		"""
		Update thumbnails for all cards.
		
		Args:
			thumbnails: List of QPixmap thumbnails
		"""
		for idx, thumbnail in enumerate(thumbnails):
			if idx < len(self.cards) and thumbnail:
				self.cards[idx].setThumbnail(thumbnail)
	#--------------------------------------------------
	# updateThumbnails ]/*}}}*/

	# onCardDoubleClick [/*{{{*/
	#--------------------------------------------------
	def onCardDoubleClick(self, tabIndex):
		"""Handle card double click."""
		self.cardDoubleClicked.emit(tabIndex)
	#--------------------------------------------------
	# onCardDoubleClick ]/*}}}*/

#--------------------------------------------------
# CardView ]/*}}}*/


# vim: foldmethod=marker
# vim: ts=4 sw=4
# MB_VIEW