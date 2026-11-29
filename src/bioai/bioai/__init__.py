"""bioai — short-name install for praisonai-bio."""

from praisonai_bio import *  # noqa: F403
from praisonai_bio import __doc__ as _doc

__doc__ = _doc or __doc__
__all__ = [name for name in dir() if not name.startswith("_")]
