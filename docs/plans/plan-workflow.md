# Plan Workflow

Ideas and proposals are evaluated before they are implemented. This workflow keeps the reasoning behind project decisions documented.

```mermaid
flowchart TD
    A[New idea] --> B[For Consideration]
    B --> C{Evaluate proposal}
    C -->|Accepted| D[Approved]
    C -->|Rejected| E[Denied]
    D --> F[Implementation]
    F --> G[Completed]
```

## Workflow

1. Add new proposals to `docs/plans/for-consideration.md`.
2. Evaluate the proposal, including benefits, drawbacks, and implementation implications.
3. If accepted, move its documentation to `docs/plans/approved.md` and track implementation.
4. If rejected, move its documentation to `docs/plans/denied.md`, including why and under what conditions it might be reconsidered.
5. When approved work is implemented, mark it completed in the approved plans document.

Keep the proposal details and decision rationale when moving a plan between statuses.

## Plan status progression

- For Consideration
    ![Status](https://img.shields.io/badge/Status-For_Consideration-E5C100)
- Approved:
    ![Status](https://img.shields.io/badge/Status-Approved-2DA44E)
- Denied:
    ![Status](https://img.shields.io/badge/Status-Denied-D73A49)
- In Development
    ![In Development](https://img.shields.io/badge/Status-In_Development-F0883E)
- Completed:
    ![Completed](https://img.shields.io/badge/Status-Completed-0969DA)