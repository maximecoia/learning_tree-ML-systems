/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   output.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/23 14:08:24 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * op_name: the name of an operation.
 *
 * Receives op, one of OP_SA to OP_RRR, and returns its name: OP_SA gives
 * "sa", OP_PB "pb", OP_RRA "rra", OP_RRR "rrr", in the order of push_swap.h.
 */
const char	*op_name(int op)
{
	if (op == OP_SA)
		return ("sa");
	if (op == OP_SB)
		return ("sb");
	if (op == OP_SS)
		return ("ss");
	if (op == OP_PA)
		return ("pa");
	if (op == OP_PB)
		return ("pb");
	if (op == OP_RA)
		return ("ra");
	if (op == OP_RB)
		return ("rb");
	if (op == OP_RR)
		return ("rr");
	if (op == OP_RRA)
		return ("rra");
	if (op == OP_RRB)
		return ("rrb");
	if (op == OP_RRR)
		return ("rrr");
	return ("");
}

/*
 * record_op: count an operation and append its name.
 *
 * Counts op, in op_counts[op] and in total_ops, then appends its name and
 * one '\n' to the buffer output, from output_len on, which moves past
 * them. The buffer never overflows: when the longest name and its '\n'
 * might not fit, it is written out first, by flush_ops.
 * PB, RA then RRA leave "pb\nra\nrra\n", 10 bytes, three counts at 1, and
 * total_ops at 3.
 */
void	record_op(t_state *state, int op)
{
	const char	*name;
	int			i;

	name = op_name(op);
	if (state->output_len + 4 > OUTPUT_SIZE)
		flush_ops(state);
	i = 0;
	while (name[i])
	{
		state->output[state->output_len] = name[i];
		state->output_len++;
		i++;
	}
	state->output[state->output_len] = '\n';
	state->output_len++;
	state->op_counts[op]++;
	state->total_ops++;
}

/*
 * flush_ops: write the buffer out.
 *
 * Writes the output_len bytes of the buffer on fd 1, the standard output,
 * then empties it: output_len back to 0. An empty buffer writes nothing.
 * Called when the buffer is nearly full, and once after the sort.
 */
void	flush_ops(t_state *state)
{
	if (state->output_len > 0)
		write(1, state->output, state->output_len);
	state->output_len = 0;
}

/*
 * put_str: a string on a descriptor.
 *
 * Writes the characters of str on fd, without its '\0'. "" writes nothing.
 */
void	put_str(int fd, const char *str)
{
	int	len;

	len = 0;
	while (str[len])
		len++;
	write(fd, str, len);
}

/*
 * put_nbr: a number in decimal.
 *
 * Writes number in decimal on fd. number is 0 or more: counts and
 * percentages never go below 0. 0 writes "0", 6784 writes "6784", and the
 * largest long its nineteen digits.
 */
void	put_nbr(int fd, long number)
{
	char	digit;

	if (number >= 10)
		put_nbr(fd, number / 10);
	digit = '0' + number % 10;
	write(fd, &digit, 1);
}
