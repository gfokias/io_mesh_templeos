#include "decompress.h"

#include <assert.h>
#include <limits.h>
#include <math.h>
#include <memory.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MAX_BITS 12

#define COMPRESSION_NONE 1
#define COMPRESSION_7BIT 2
#define COMPRESSION_8BIT 3

struct Entry
{
  Entry* next;
  int16_t base_code;
  int8_t character;
};

struct Ctx
{
  FILE* input;
  int64_t input_position; /* bits */

  FILE* output;

  int64_t compressed_size;
  int64_t uncompressed_size;
  int8_t compression_type;

  int min_entry;
  int entry_i;
  int code_size;

  Entry* current_entry;
  Entry* next_entry;

  int8_t stack[1 << MAX_BITS];
  int stack_length;

  Entry entry[1 << MAX_BITS];
  Entry* hash[1 << MAX_BITS];
};

void copy(FILE* input, FILE* output)
{
  while (not feof(input)) {
    putc(getc(input), output);
  }
}

int get_code(Ctx& ctx)
{
  unsigned int value;

  fseek(ctx.input, ctx.input_position/CHAR_BIT, SEEK_SET);
  fread(&value, 1, sizeof(value), ctx.input);

  value >>= ctx.input_position % CHAR_BIT;
  value &= (1ul << ctx.code_size) - 1;

  ctx.input_position += ctx.code_size;

  return value;
}

bool can_write(Ctx& ctx)
{
  return not ferror(ctx.output);
}

bool can_read(Ctx& ctx)
{
  return ctx.input_position + ctx.code_size <= ctx.compressed_size * CHAR_BIT;
}

bool can_pop(Ctx& ctx)
{
  return ctx.stack_length > 0;
}

void push(char ch, Ctx& ctx)
{
  assert(ctx.stack_length < sizeof(ctx.stack)/sizeof(*ctx.stack));
  ctx.stack[ctx.stack_length++] = ch;
}

char pop(Ctx& ctx)
{
  assert(can_pop(ctx));
  return ctx.stack[--ctx.stack_length];
}

bool is_character(int16_t code, Ctx& ctx)
{
  return code < ctx.min_entry;
}

void seek_hashless_entry_index(Ctx& ctx)
{
  do {
    ctx.entry_i++;

    if (ctx.entry_i == 1 << ctx.code_size) {
      ctx.entry_i = ctx.min_entry;
    }
  } while (ctx.hash[ctx.entry_i] != NULL);
}

void unlink_hash_entry(Entry*& hash, Entry* to_unlink)
{
  if (hash == NULL) {
    return;
  }

  if (hash == to_unlink) {
    hash = to_unlink->next;
    return;
  }

  unlink_hash_entry(hash->next, to_unlink);
}

void load_next_entry(Ctx& ctx)
{
  ctx.current_entry = ctx.next_entry;

  if (ctx.code_size < MAX_BITS) {
      ctx.next_entry = &ctx.entry[ctx.entry_i++];
      return;
  }

  seek_hashless_entry_index(ctx);
  ctx.next_entry = &ctx.entry[ctx.entry_i];
  unlink_hash_entry(ctx.hash[ctx.next_entry->base_code], ctx.next_entry);
}

bool should_extend_code(Ctx& ctx)
{
  return (ctx.code_size < MAX_BITS) and (ctx.entry_i == (1 << ctx.code_size));
}

void initialize(Ctx& ctx)
{
  fread(&ctx.compressed_size, sizeof(ctx.compressed_size), 1, ctx.input);
  fread(&ctx.uncompressed_size, sizeof(ctx.uncompressed_size), 1, ctx.input);
  fread(&ctx.compression_type, sizeof(ctx.compression_type), 1, ctx.input);

  if (ferror(ctx.input)) {
    return;
  }

  switch (ctx.compression_type) {
  case COMPRESSION_NONE:
    return;

  case COMPRESSION_7BIT:
    ctx.code_size = 8;
    break;

  case COMPRESSION_8BIT:
    ctx.code_size = 9;
    break;

  default:
    return;
  }

  ctx.min_entry = 1 << (ctx.code_size - 1);
  ctx.entry_i = ctx.min_entry;
  ctx.input_position = ftell(ctx.input) * CHAR_BIT;

  load_next_entry(ctx);
}

bool valid_header(Ctx& ctx)
{
  return
    ctx.compressed_size > 0 and
    ctx.uncompressed_size > 0 and
    (ctx.compression_type == COMPRESSION_NONE or
     ctx.compression_type == COMPRESSION_7BIT or
     ctx.compression_type == COMPRESSION_8BIT);
}

void expand(Ctx& ctx)
{
  int16_t base_code, last_code, code, last_character;

  last_code = get_code(ctx);
  putc(last_code, ctx.output);
  last_character = last_code;

  load_next_entry(ctx);

  while (can_read(ctx) and can_write(ctx)) {
    base_code = get_code(ctx);

    if (ctx.current_entry == &ctx.entry[base_code]) {
      fprintf(stderr, "%i %i\n", base_code, code);
      push(last_character, ctx);
      code = last_code;
    } else {
      code = base_code;
    }

    while (not is_character(code, ctx)) {
      push(ctx.entry[code].character, ctx);
      code = ctx.entry[code].base_code;
    }

    push(code, ctx);

    *ctx.current_entry = (Entry){
      .next = ctx.hash[last_code],
      .base_code = last_code,
      .character = (int8_t) code,
    };
    ctx.hash[last_code] = ctx.current_entry;

    load_next_entry(ctx);

    if (should_extend_code(ctx)) {
      ctx.code_size++;
    }

    while (can_pop(ctx)) {
      putc(pop(ctx), ctx.output);
    }

    last_code = base_code;
    last_character = code;
  }
}

bool decompress(FILE* input, FILE* output)
{
  Ctx ctx = {};

  ctx.input = input;
  ctx.output = output;

  initialize(ctx);

  if (not valid_header(ctx)) {
    return false;
  }

  if (ctx.compression_type == COMPRESSION_NONE) {
    copy(ctx.input, ctx.output);
  } else {
    expand(ctx);
  }

  return true;
}

int main()
{
  decompress(fopen("/mnt/Demo/Games/Talons.HC.Z", "r"), stdout);
}
