/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   complex.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/25 15:56:28 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

static void	split_b(t_state *state, int low, int count);

/*
 * push_low_to_b: look at the count elements on top of a once.
 *
 * A rank below pivot goes to b with pb, the others turn to the bottom of a
 * with ra. Returns how many went to b.
 * On 2 0 3 1 with pivot 2: ra pb ra pb, returns 2.
 */
static int	push_low_to_b(t_state *state, int pivot, int count)
{
	int	pushed;

	pushed = 0;
	while (count > 0)
	{
		if (state->a.values[0] < pivot)
		{
			apply_op(state, OP_PB);
			pushed++;
		}
		else
			apply_op(state, OP_RA);
		count--;
	}
	return (pushed);
}

/*
 * push_high_to_a: look at the count elements on top of b once.
 *
 * A rank from pivot up goes back to a with pa, the others turn to the
 * bottom of b with rb. Returns how many went to a.
 * On 1 0 with pivot 1: pa rb, returns 1.
 */
static int	push_high_to_a(t_state *state, int pivot, int count)
{
	int	pushed;

	pushed = 0;
	while (count > 0)
	{
		if (state->b.values[0] >= pivot)
		{
			apply_op(state, OP_PA);
			pushed++;
		}
		else
			apply_op(state, OP_RB);
		count--;
	}
	return (pushed);
}

/*
 * split_a: sort the count elements on top of a.
 *
 * They hold the ranks low to low + count - 1, in any order. The pivot is
 * the middle rank. The small half goes to b, the big half stays in a. If a
 * holds other elements below, rra brings the big half back on top. Then
 * each half is sorted the same way.
 * On 2 0 3 1 with low 0: ra pb ra pb, then split_a on 3 2 and split_b.
 */
static void	split_a(t_state *state, int low, int count)
{
	int	pivot;
	int	kept;

	if (count == 2 && state->a.values[0] > state->a.values[1])
		apply_op(state, OP_SA);
	if (count <= 2)
		return ;
	pivot = low + count / 2;
	kept = count - push_low_to_b(state, pivot, count);
	if (state->a.size > kept)
		rotate_a_by(state, -kept);
	split_a(state, pivot, kept);
	split_b(state, low, count - kept);
}

/*
 * split_b: move the count elements on top of b back to a, sorted.
 *
 * They hold the ranks low to low + count - 1. The big half goes back to a
 * and is sorted there. The small half stays in b, rrb brings it back on top
 * if b holds other elements below, and it is moved the same way.
 * One element only needs pa.
 */
static void	split_b(t_state *state, int low, int count)
{
	int	pivot;
	int	pushed;

	if (count == 1)
		apply_op(state, OP_PA);
	if (count <= 1)
		return ;
	pivot = low + count / 2;
	pushed = push_high_to_a(state, pivot, count);
	if (state->b.size > count - pushed)
		rotate_b_by(state, -(count - pushed));
	split_a(state, pivot, pushed);
	split_b(state, low, count - pushed);
}

/*
 * sort_complex: the complex strategy, a quicksort on the two stacks.
 *
 * Sorts a, holding the ranks 0 to n - 1, and leaves b empty. Each split
 * halves its part, so a rank moves about log2(n) times: O(n log n).
 */
void	sort_complex(t_state *state)
{
	split_a(state, 0, state->a.size);
}
