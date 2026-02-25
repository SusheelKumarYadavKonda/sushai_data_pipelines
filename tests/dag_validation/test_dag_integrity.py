"""
DAG Integrity Tests
===================
Runs in CI on every PR. Catches broken DAGs before they reach the scheduler.

What this tests:
  - Every .py file in dags/ imports without Python errors
  - No circular task dependencies (DAG has no cycles)
  - Every DAG has required metadata: tags, owner

Run locally:
  pytest tests/dag_validation/ -v
"""

from pathlib import Path

import pytest
from airflow.models import DagBag

DAGS_FOLDER = Path(__file__).parents[2] / "dags"


@pytest.fixture(scope="session")
def dag_bag():
    """Load all DAGs once per session. DagBag collects import errors silently."""
    return DagBag(dag_folder=str(DAGS_FOLDER), include_examples=False)


@pytest.fixture(scope="session")
def all_dags(dag_bag):
    """Return list of (dag_id, dag) tuples for parametrized tests."""
    return list(dag_bag.dags.items())


def test_no_import_errors(dag_bag):
    """All DAG files must import cleanly — zero errors allowed."""
    assert dag_bag.import_errors == {}, (
        "DAG import errors:\n"
        + "\n".join(f"  {path}: {err}" for path, err in dag_bag.import_errors.items())
    )


def test_dags_load(dag_bag):
    """DagBag should load without crashing. Passes even when dags/ is empty."""
    assert dag_bag is not None


def test_each_dag_has_tags(dag_bag, all_dags):
    """Every DAG must have at least one tag for UI filtering."""
    missing = [dag_id for dag_id, dag in all_dags if not dag.tags]
    assert not missing, (
        f"These DAGs are missing tags: {missing}\n"
        "Add tags=['category', 'source'] to each DAG definition."
    )


def test_each_dag_has_owner(dag_bag, all_dags):
    """Every DAG must have a non-default owner."""
    bad = [dag_id for dag_id, dag in all_dags if dag.owner in ("", "airflow")]
    assert not bad, (
        f"These DAGs use default owner: {bad}\n"
        "Set owner='your-name' in default_args."
    )


def test_each_dag_has_no_cycles(dag_bag, all_dags):
    """No DAG should have circular task dependencies."""
    for dag_id, dag in all_dags:
        dag.test_cycle()    # raises if a cycle exists
