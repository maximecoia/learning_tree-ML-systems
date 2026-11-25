/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   bench.c                                            :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/23 18:00:34 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * put_percent: a disorder in percent.
 *
 * Writes the disorder on fd 2, as a percentage with two decimals, rounded
 * to the nearest hundredth, then a '\n'. 2 mistakes out of 3 pairs write
 * "66.67%\n", 81 out of 2000 "4.05%\n", 4 out of 10 "40.00%\n", and no pair
 * at all "0.00%\n".
 */
static void	put_percent(t_disorder disorder)
{
	long	hundredths;

	hundredths = 0;
	if (disorder.pairs > 0)
		hundredths = (disorder.mistakes * 10000 + disorder.pairs / 2)
			/ disorder.pairs;
	put_nbr(2, hundredths / 100);
	put_str(2, ".");
	if (hundredths % 100 < 10)
		put_str(2, "0");
	put_nbr(2, hundredths % 100);
	put_str(2, "%\n");
}

/*
 * put_op_counts: the eleven counts.
 *
 * Writes on fd 2 the count of each operation, sa to pb on one line, ra to
 * rrr on the next, each line starting with "[bench]". With pa 2, pb 2,
 * ra 4 and rra 1:
 *   [bench] sa: 0 sb: 0 ss: 0 pa: 2 pb: 2
 *   [bench] ra: 4 rb: 0 rr: 0 rra: 1 rrb: 0 rrr: 0
 */
static void	put_op_counts(const t_state *state)
{
	int	op;

	put_str(2, "[bench]");
	op = 0;
	while (op < OP_COUNT)
	{
		if (op == OP_RA)
			put_str(2, "\n[bench]");
		put_str(2, " ");
		put_str(2, op_name(op));
		put_str(2, ": ");
		put_nbr(2, state->op_counts[op]);
		op++;
	}
	put_str(2, "\n");
}

/*
 * print_bench: the five lines of --bench.
 *
 * Writes the bench on fd 2, the standard error, never on fd 1, which
 * carries the operations alone: the disorder, the strategy and its class,
 * the total, then the counts. Under ADAPTIVE, the class is the one of the
 * regime the disorder falls in; a forced selector keeps its own.
 * ./push_swap --bench 4 67 3 87 23 writes, after its operations:
 *   [bench] disorder: 40.00%
 *   [bench] strategy: Adaptive / O(n√n)
 *   [bench] total_ops: 9
 *   [bench] sa: 0 sb: 0 ss: 0 pa: 2 pb: 2
 *   [bench] ra: 4 rb: 0 rr: 0 rra: 1 rrb: 0 rrr: 0
 */
void	print_bench(const t_state *state, t_disorder disorder, int strategy)
{
	int	complexity_class;

	complexity_class = strategy;
	if (strategy == ADAPTIVE)
		complexity_class = disorder_regime(disorder);
	put_str(2, "[bench] disorder: ");
	put_percent(disorder);
	put_str(2, "[bench] strategy: ");
	put_str(2, strategy_name(strategy));
	put_str(2, " / ");
	put_str(2, class_name(complexity_class));
	put_str(2, "\n[bench] total_ops: ");
	put_nbr(2, state->total_ops);
	put_str(2, "\n");
	put_op_counts(state);
}
