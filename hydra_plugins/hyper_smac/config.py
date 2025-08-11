"""Config for HyperSMAC sweeper."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional, Union

from hydra.core.config_store import ConfigStore


@dataclass
class HyperSMACConfig:
    """Config for HyperSMAC sweeper."""

    _target_: str = "hydra_plugins.hypersweeper.hypersweeper.Hypersweeper"
    opt_constructor: str = "hydra_plugins.hyper_smac.hyper_smac.make_smac"
    search_space: Optional[dict] = field(default_factory=dict)
    resume: Union[str, bool] = False
    budget: Optional[Any] = None
    n_trials: Optional[int] = None
    budget_variable: Optional[str] = None
    loading_variable: Optional[str] = None
    saving_variable: Optional[str] = None
    sweeper_kwargs: Optional[dict] = field(default_factory=dict)


ConfigStore.instance().store(
    group="hydra/sweeper",
    name="HyperSMAC",
    node=HyperSMACConfig,
    provider="hypersweeper",
)
