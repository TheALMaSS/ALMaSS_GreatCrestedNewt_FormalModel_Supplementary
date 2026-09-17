"""Female reproductive-state demonstration from Formal Model Section 4.6."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ReproductiveState:
    """Female state carried between daily breeding updates."""

    mated: bool = False
    eggs_produced: int = 0


@dataclass(frozen=True)
class BreedingDayResult:
    """State and output from one active day in a breeding pond."""

    state: ReproductiveState
    eggs_laid: int
    action: str


def breeding_entry_allowed(eggs_produced: int, seasonal_quota: int = 100) -> bool:
    """Return whether a female still has a seasonal egg allowance."""

    if eggs_produced < 0 or seasonal_quota < 0:
        raise ValueError("Egg counts and the seasonal quota cannot be negative")
    return eggs_produced < seasonal_quota


def breeding_day(
    state: ReproductiveState,
    *,
    male_present: bool,
    reproductively_inhibited: bool = False,
    daily_batch: int = 5,
    seasonal_quota: int = 100,
) -> BreedingDayResult:
    """Apply the ordered female-breeding rules for one active day.

    Mate detection occupies the first breeding update. Egg laying can therefore
    begin on the next breeding day. The final batch is capped at the remaining
    seasonal allowance.
    """

    if daily_batch < 0 or seasonal_quota < 0 or state.eggs_produced < 0:
        raise ValueError("Egg counts, batch size and quota cannot be negative")
    if state.eggs_produced >= seasonal_quota:
        return BreedingDayResult(
            ReproductiveState(False, state.eggs_produced), 0, "quota_complete"
        )
    if not state.mated:
        if male_present:
            return BreedingDayResult(
                ReproductiveState(True, state.eggs_produced), 0, "mate_detected"
            )
        return BreedingDayResult(state, 0, "seeking_mate")
    if reproductively_inhibited:
        return BreedingDayResult(
            state, 0, "reproductively_inhibited_remain_breeding"
        )

    eggs_laid = min(daily_batch, seasonal_quota - state.eggs_produced)
    return BreedingDayResult(
        ReproductiveState(True, state.eggs_produced + eggs_laid), eggs_laid, "lay_eggs"
    )


def annual_reset(state: ReproductiveState) -> ReproductiveState:
    """Clear mating status and the seasonal egg tally on 1 January."""

    return ReproductiveState()
