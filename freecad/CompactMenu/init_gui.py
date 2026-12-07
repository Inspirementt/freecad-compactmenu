"""Startup integration for Compact Menu."""

from PySide import QtCore, QtGui, QtWidgets
import FreeCADGui as Gui


TOOLBAR_NAME = "CompactMenuToolbar"
TOOLBAR_TITLE = "Compact Menu"


def _build_popup(popup, menubar):
    """Rebuild the popup from the current menu bar actions."""
    popup.clear()

    for action in menubar.actions():
        if action.isSeparator():
            popup.addSeparator()
            continue

        source_menu = action.menu()
        if source_menu is not None:
            # Create a popup submenu and reuse the original menu actions.
            proxy_menu = popup.addMenu(action.text())
            proxy_menu.setIcon(action.icon())
            proxy_menu.addActions(source_menu.actions())
        else:
            popup.addAction(action)

    popup.addSeparator()

    visible = menubar.isVisible()
    restore_action = popup.addAction(
        "Hide traditional menu bar" if visible
        else "Show traditional menu bar"
    )
    restore_action.triggered.connect(
        lambda checked=False, state=not visible: menubar.setVisible(state)
    )

def _place_toolbar():
    mw = Gui.getMainWindow()

    toolbar = mw.findChild(
        QtWidgets.QToolBar, TOOLBAR_NAME
    )

    if toolbar is None:
        return

    top_area = QtCore.Qt.ToolBarArea.TopToolBarArea

    # Find the Workbench selector toolbar.
    workbench_toolbar = mw.findChild(
        QtWidgets.QToolBar, "Workbench"
    )

    if workbench_toolbar is not None:
        mw.insertToolBar(workbench_toolbar, toolbar)
    else:
        mw.addToolBar(top_area, toolbar)

    toolbar.setMovable(False)
    toolbar.setFloatable(False)
    toolbar.show()


def _on_workbench_activated(name):
    # Let FreeCAD finish restoring its toolbar layout.
    QtCore.QTimer.singleShot(100, _place_toolbar)

    # Second pass in case another layout update happens afterwards.
    QtCore.QTimer.singleShot(300, _place_toolbar)


def _install():
    mw = Gui.getMainWindow()

    if mw is None:
        return

    menubar = mw.menuBar()

    toolbar = mw.findChild(
        QtWidgets.QToolBar, TOOLBAR_NAME
    )

    if toolbar is None:
        toolbar = QtWidgets.QToolBar(TOOLBAR_TITLE, mw)
        toolbar.setObjectName(TOOLBAR_NAME)

        toolbar.setMovable(False)
        toolbar.setFloatable(False)

        button = QtWidgets.QToolButton(toolbar)
        button.setToolTip("Open FreeCAD menus")
        button.setAccessibleName("FreeCAD menu")
        button.setIcon(mw.windowIcon())
        button.setAutoRaise(True)

        popup = QtWidgets.QMenu(button)
        popup.aboutToShow.connect(
            lambda: _build_popup(popup, menubar)
        )

        button.clicked.connect(
            lambda: popup.exec(
                button.mapToGlobal(
                    button.rect().bottomLeft()
                )
            )
        )

        toolbar.addWidget(button)
        mw.addToolBar(
            QtCore.Qt.ToolBarArea.TopToolBarArea,
            toolbar
        )

    # Connect regardless of whether toolbar already existed.
    try:
        mw.workbenchActivated.disconnect(
            _on_workbench_activated
        )
    except (AttributeError, RuntimeError, TypeError):
        pass

    mw.workbenchActivated.connect(
        _on_workbench_activated
    )

    _place_toolbar()

    menubar.hide()
    toolbar.show()


QtCore.QTimer.singleShot(0, _install)
