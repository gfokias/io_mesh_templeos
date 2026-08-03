#include <Python.h>
#include "decompress.h"

struct Streams
{
  FILE* input;
  FILE* output;

  char* output_buffer;
  size_t output_size;
};

void close_streams(Streams& streams)
{
  if (streams.input != NULL) {
    fclose(streams.input);
  }

  if (streams.output != NULL) {
    fclose(streams.output);
  }

  if (streams.output_buffer != NULL) {
    free(streams.output_buffer);
  }
}

bool initialize_input_and_output_streams(Streams& streams, PyObject* object)
{
  streams.input = fmemopen(PyBytes_AsString(object), PyBytes_Size(object), "r");

  if (streams.input == NULL) {
    PyErr_SetString(PyExc_RuntimeError, "fmemopen");
    return false;
  }

  streams.output = open_memstream(&streams.output_buffer, &streams.output_size);

  if (streams.output == NULL) {
    close_streams(streams);
    PyErr_SetString(PyExc_RuntimeError, "open_memstream");
    return NULL;
  }

  return true;
}

static PyObject* from_bytes(PyObject* Py_UNUSED(self), PyObject* object)
{
  PyObject* expanded;
  Streams streams = {};
  bool ok;

  if (not PyBytes_Check(object)) {
    return NULL;
  }

  ok = initialize_input_and_output_streams(streams, object);

  if (not ok) {
    return NULL;
  }

  ok = decompress(streams.input, streams.output);
  fflush(streams.output);

  if (ok) {
    expanded = PyBytes_FromStringAndSize(streams.output_buffer, streams.output_size);
  } else {
    expanded = NULL;
    PyErr_SetString(PyExc_RuntimeError, "Could not decompress data");
  }

  close_streams(streams);
  return expanded;
}


PyMODINIT_FUNC PyInit_decompress(void)
{
  static PyMethodDef method = {
    .ml_name = "from_bytes",
    .ml_meth = (PyCFunction) from_bytes,
    .ml_flags = METH_O,
    .ml_doc = PyDoc_STR(
      "Decompress bytes and return a bytes object containing the uncompressed data."
    )
  };

  static PyModuleDef module = {
    .m_base = PyModuleDef_HEAD_INIT,
    .m_name = "decompress",
    .m_doc = PyDoc_STR("Functions for one-shot decompression of TempleOS data"),
    .m_methods = &method,
  };

  return PyModuleDef_Init(&module);
}
