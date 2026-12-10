import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import autosar
import tempfile
import unittest
from unittest import mock

ECU_EXTRACT_ARXML = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00049.xsd">
  <AR-PACKAGES>
    <AR-PACKAGE>
      <SHORT-NAME>Systems</SHORT-NAME>
      <ELEMENTS>
        <SYSTEM>
          <SHORT-NAME>EcuExtract</SHORT-NAME>
          <CATEGORY>ECU_EXTRACT</CATEGORY>
          <CLIENT-ID-DEFINITION-SET-REFS>
            <CLIENT-ID-DEFINITION-SET-REF DEST="CLIENT-ID-DEFINITION-SET">/Systems/ClientIds1</CLIENT-ID-DEFINITION-SET-REF>
            <CLIENT-ID-DEFINITION-SET-REF DEST="CLIENT-ID-DEFINITION-SET">/Systems/ClientIds2</CLIENT-ID-DEFINITION-SET-REF>
          </CLIENT-ID-DEFINITION-SET-REFS>
          <ROOT-SOFTWARE-COMPOSITIONS>
            <ROOT-SW-COMPOSITION-PROTOTYPE>
              <SHORT-NAME>Root</SHORT-NAME>
              <SOFTWARE-COMPOSITION-TREF DEST="COMPOSITION-SW-COMPONENT-TYPE">/Systems/Composition</SOFTWARE-COMPOSITION-TREF>
            </ROOT-SW-COMPOSITION-PROTOTYPE>
          </ROOT-SOFTWARE-COMPOSITIONS>
        </SYSTEM>
      </ELEMENTS>
    </AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>
"""


class ARXML4SystemTest(unittest.TestCase):

    def test_parse_client_id_definition_set_refs(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, 'ecu_extract.arxml')
            with open(path, 'w') as fh:
                fh.write(ECU_EXTRACT_ARXML)
            # Unsupported tags must not be silently skipped by this test
            with mock.patch.dict(os.environ, {'AUTOSAR_IGNORE_NOT_IMPLEMENTED_ERROR': '0'}):
                ws = autosar.workspace(version="4.2.2")
                ws.loadXML(path)
        system = ws.find('/Systems/EcuExtract')
        self.assertIsInstance(system, autosar.system.SystemV4)
        self.assertEqual(system.category, 'ECU_EXTRACT')
        self.assertEqual(system.clientIdDefinitionSetRefs, ['/Systems/ClientIds1', '/Systems/ClientIds2'])
        self.assertEqual([c.name for c in system.rootSoftwareCompositions], ['Root'])


if __name__ == '__main__':
    unittest.main()
